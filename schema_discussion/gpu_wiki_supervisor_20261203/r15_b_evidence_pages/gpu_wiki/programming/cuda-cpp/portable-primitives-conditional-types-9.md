# PORTABLE primitives · 复合类型与条件选择（9）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-9a3b95a25d31ba0"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `char2` 成立。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L37)

<a id="pred-d9dabd297c5a352"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `char3` 成立。 [原特化第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L38)

<a id="pred-4f23e42295c2e19"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `char4` 成立。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L39)

<a id="pred-f1f2d320b4131a2"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `dim3` 成立。 [原特化第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L196)

<a id="pred-23b91fab33a4f9f"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `dim3` 成立。 [原特化第 261 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L261)

<a id="pred-7b635b6d5758fd8"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `double1` 成立。 [原特化第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L186)

<a id="pred-9e8af1b14dd7b74"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `double2` 成立。 [原特化第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L187)

<a id="pred-a62a529d7beb942"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `double3` 成立。 [原特化第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L188)

<a id="pred-5c99b952d9d556a"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `float1` 成立。 [原特化第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L172)

<a id="pred-f857f88ce17da7b"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `float2` 成立。 [原特化第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L173)

<a id="pred-2bbc27b14849adf"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `float3` 成立。 [原特化第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L174)

<a id="pred-0e569d639584fba"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `float4` 成立。 [原特化第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L175)

<a id="pred-53fdb09e90df664"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `int1` 成立。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L76)

<a id="pred-d46cbfc5adfd54c"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `int2` 成立。 [原特化第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L77)

<a id="pred-1b779305cf58016"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `int3` 成立。 [原特化第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L78)

<a id="pred-2b00a3240c5633b"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `int4` 成立。 [原特化第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L79)

<a id="pred-88bd6d8272a5f2c"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `long1` 成立。 [原特化第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L100)

<a id="pred-6c92b806f339f6c"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `long2` 成立。 [原特化第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L101)

<a id="pred-d77dc50ca68101b"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `long3` 成立。 [原特化第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L102)

<a id="pred-6c4093b9df99070"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `longlong1` 成立。 [原特化第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L138)

<a id="pred-9e451a7afd8cf97"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `longlong2` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L139)

<a id="pred-2d48f2d2396cc02"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `longlong3` 成立。 [原特化第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L140)

<a id="pred-e6b3fd43f475623"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `short1` 成立。 [原特化第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L56)

<a id="pred-493a4d700fc5b29"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `short2` 成立。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L57)

<a id="pred-8339ab5420fe4ad"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `short3` 成立。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L58)

<a id="pred-6546425171b134d"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `short4` 成立。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L59)

<a id="pred-5da615e9b4de55b"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uchar1` 成立。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L46)

<a id="pred-0bee5b650fce779"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uchar2` 成立。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L47)

<a id="pred-d87f2c0b4607136"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uchar3` 成立。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L48)

<a id="pred-557ddb085ca7e49"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uchar4` 成立。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L49)

<a id="pred-88a1f487499d2cb"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uint1` 成立。 [原特化第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L86)

<a id="pred-1e6c6fa49314555"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uint2` 成立。 [原特化第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L87)

<a id="pred-36d39416cb65628"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uint3` 成立。 [原特化第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L88)

<a id="pred-ce78002a0dab98a"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `uint4` 成立。 [原特化第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L89)

<a id="pred-e1f5c4dad4a25ec"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ulong1` 成立。 [原特化第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L119)

<a id="pred-f6598dd2767f6a7"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ulong2` 成立。 [原特化第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L120)

<a id="pred-63d453b3ab09c2c"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ulong3` 成立。 [原特化第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L121)

<a id="pred-f045f1a9be6c87f"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ulonglong1` 成立。 [原特化第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L157)

<a id="pred-de5f9224fee4ac6"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ulonglong2` 成立。 [原特化第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L158)

<a id="pred-4724adc83842e59"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ulonglong3` 成立。 [原特化第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L159)

<a id="pred-42d8bca44b2c9e5"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ushort1` 成立。 [原特化第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L66)

<a id="pred-83a1445579f42c2"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ushort2` 成立。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L67)

<a id="pred-a872f95c7410b29"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ushort3` 成立。 [原特化第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L68)

<a id="pred-c7469f9dbd8d2ef"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `ushort4` 成立。 [原特化第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L69)

<a id="pred-9219c0b1d502b9b"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::__all_arch_ids()`。 [原特化第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/all_arch_ids.pass.cpp#L20)

<a id="pred-465073f14f1224c"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::__is_specific_arch(cuda::arch_id{})`。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/is_specific_arch.pass.cpp#L21)

<a id="pred-3e183a64b06300b"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::compute_capability{}.get()`。 [原特化第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L137)

<a id="pred-fdc383fae5c4d9d"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::compute_capability{}.major()`。 [原特化第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L153)

<a id="pred-8ba9307078a2ba6"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::compute_capability{}.major_cap()`。 [原特化第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L146)

<a id="pred-9d33252a793f548"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::compute_capability{}.minor()`。 [原特化第 168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L168)

<a id="pred-903beefd05be05a"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::compute_capability{}.minor_cap()`。 [原特化第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L161)

<a id="pred-3d0d8968d23ee91"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::is_power_of_two(R(0))`。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/pow2.pass.cpp#L26)

<a id="pred-237910aaabe4197"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::next_power_of_two(R(0))`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/pow2.pass.cpp#L24)

<a id="pred-ed0bc3e72e9f2f5"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::prev_power_of_two(R(0))`。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/pow2.pass.cpp#L25)

<a id="pred-96e9686d702af46"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::ptr_in_range(nullptr_int, nullptr_int, nullptr_int)`。 [原特化第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/ptr_in_range.pass.cpp#L64)

<a id="pred-dfe7a0d9c82de9a"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::stream_ref{stream}`。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.constructor.pass.cpp#L32)

<a id="pred-d47fe30d059d828"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::sub_overflow(int{}, int{})`。 [原特化第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/sub_overflow.pass.cpp#L206)

<a id="pred-81db2420a2ab6c5"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::sub_overflow<unsigned>(declval<unsigned&>(), int{}, int{})`。 [原特化第 207 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/sub_overflow.pass.cpp#L207)

<a id="pred-06d3dce9b5ac95e"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::to_arch_id(cuda::compute_capability{})`。 [原特化第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L118)

<a id="pred-bb5abfd9ec7b506"></a> `::test`。该表达式须保证不抛出异常；判定实参 `cuda::to_arch_specific_id(cuda::compute_capability{})`。 [原特化第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L129)

<a id="pred-34f369a976dccb7"></a> `::test`。该表达式须保证不抛出异常；判定实参 `declval<HQR>()[size_t{}]`。 [原特化第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L53)

<a id="pred-49db1c866a48608"></a> `::test`。该表达式须保证不抛出异常；判定实参 `declval<const HQR>()[size_t{}]`。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L42)

<a id="pred-75483b482f31c53"></a> `::test`。该表达式须保证不抛出异常；判定实参 `operator<(cuda::compute_capability{}, cuda::compute_capability{})`。 [原特化第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L199)

<a id="pred-64d958d93507daf"></a> `::test`。该表达式须保证不抛出异常；判定实参 `operator>(cuda::compute_capability{}, cuda::compute_capability{})`。 [原特化第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L201)

<a id="pred-200a4e586a4bc75"></a> `::test`。该表达式须保证不抛出异常；判定实参 `static_cast<int>(cuda::compute_capability{})`。 [原特化第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L175)

<a id="pred-1b847106119c0a6"></a> `::test`。须可平凡复制构造；实际模板参数 `cuda::compute_capability`。 [原特化第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L112)

<a id="pred-5cd06445b7b43f3"></a> `::test`。（排除以下情形（`T`、`unsigned` 必须满足“类型相同”））或（编译期类型判定 `is_constructible` 必须对 `dim3, HQR` 成立）。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L74)

<a id="pred-f09dc07c7c31c97"></a> `::test`。（排除以下情形（`has_vec` 必须为真））或（编译期类型判定 `is_nothrow_convertible` 必须对 `HQR, Vec` 成立）。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L63)

<a id="pred-3df0cb55a191c74"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `double4_16a` 成立。 [原特化第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L190)

<a id="pred-11c34d87c81124d"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `double4_32a` 成立。 [原特化第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L191)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
