# cccl · 按真实参数检查库调用（2）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-20df236ccf7fc"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L45)

<a id="api-7b2636376c89f"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L54)

<a id="api-31dc97ad42a3f"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L63)

<a id="api-1b6a25fec2248"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L103)

<a id="api-33801d23485e3"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L112)

<a id="api-0e63418f00bf6"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L121)

<a id="api-7711004bde3b7"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L36)

<a id="api-cfac54027fcd4"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a_missaligned`, `b`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L94)

<a id="api-fe2b513d9b65f"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `(const void*) (a_buff + n - 1)`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L133)

<a id="api-3f3a52058dc8d"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `(const void*) (a_buff + n)`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L131)

<a id="api-f40d200c4bafd"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `a + n - 1`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L75)

<a id="api-4e404218ded8c"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `a + n`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L73)

<a id="api-7469baac2e4b1"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `a_missaligned`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L71)

<a id="api-a135080b29d28"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `a_missaligned`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L129)

<a id="api-a1b01a79b9038"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L70)

<a id="api-284ca6a3e1cbe"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `a`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L128)

<a id="api-076188aba980a"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L46)

<a id="api-f98c97362fd02"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L55)

<a id="api-c4d0ffecc2808"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L64)

<a id="api-c76412ef4bbf4"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L104)

<a id="api-7a87498e0fcf2"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L113)

<a id="api-730d01cf0f203"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L122)

<a id="api-3a0d3c0359441"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L37)

<a id="api-59b96972e8d46"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b_missaligned`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L95)

<a id="api-31d66f5246eb3"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L44)

<a id="api-1ec2fb21cd5a6"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L53)

<a id="api-992010626bf53"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L62)

<a id="api-6aefbf4f817ae"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L102)

<a id="api-fcab38ab97844"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L111)

<a id="api-dce217cca9ae6"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size_aligned`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L120)

<a id="api-c1bdaadf8f615"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L35)

<a id="api-c9bfb0c993399"></a> **`__memcpy_async_check_pre`**（`::test`）。在进入异步内存拷贝前校验所选源、目的或对齐的前置条件。实参 `a`, `b`, `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/preconditions.pass.cpp#L93)

<a id="api-2b2fb31505aa7"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_100a>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_100`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L370)

<a id="api-582538e879f6a"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_103>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_100`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L378)

<a id="api-966543b5fb525"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_103a>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_103`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L389)

<a id="api-bf84dc172dcda"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_110>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_100`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L397)

<a id="api-8fe043113a0dd"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_110a>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_110`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L411)

<a id="api-3c7c58f4c966b"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_120a>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_120`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L432)

<a id="api-eeef57307b151"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_121>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_120`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L440)

<a id="api-c418f7560bfba"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_121a>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_121`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L451)

<a id="api-85dc058b5896c"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_88>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_86`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L311)

<a id="api-d4c7470ae9026"></a> **`arch_traits`**（`::arch_traits_t arch_traits<arch_id::sm_90a>`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_90`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L349)

<a id="api-77608294b9b74"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_100`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L488)

<a id="api-a14fef4365399"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_100a`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L490)

<a id="api-2e62871811d1c"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_103`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L492)

<a id="api-288849c232318"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_103a`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L494)

<a id="api-35bbf1b2e1f3e"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_110`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L496)

<a id="api-990228aed7f35"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_110a`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L498)

<a id="api-0cd4fb58e6f72"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_120`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L500)

<a id="api-be2d12e0ab52a"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_120a`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L502)

<a id="api-685eb1a010c68"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_121`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L504)

<a id="api-1f569a68f648e"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_121a`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L506)

<a id="api-d8704eb47ca26"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_60`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L464)

<a id="api-4170f4997f19d"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_61`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L466)

<a id="api-4c6734b6e3158"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_62`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L468)

<a id="api-f42f85e08ed17"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_70`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L470)

<a id="api-0e88bdf17e8a5"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_75`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L472)

<a id="api-15e1e657d5203"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_80`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L474)

<a id="api-0c289af92aa84"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_86`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L476)

<a id="api-b5a8be0c0af58"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_87`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L478)

<a id="api-298b7a22a0469"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_88`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L480)

<a id="api-8133e612f3561"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_89`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L482)

<a id="api-7cead39f937f5"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_90`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L484)

<a id="api-7e7b453af5cef"></a> **`arch_traits`**（`::arch_traits_t arch_traits_for`）。按指定架构选择编译期属性，未直接查询运行中的设备。模板选择 `arch_id::sm_90a`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L486)

<a id="api-804a6a4823cc1"></a> **`atomic_init`**（`::do_test_std`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&obj`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L140)

<a id="api-648c9fcdc9766"></a> **`atomic_init`**（`::do_test_std`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&obj`, `T(2)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L142)

<a id="api-057161fbc21d1"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L71)

<a id="api-e7eef2a3ae20e"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L80)

<a id="api-660e3c9c3bd74"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L71)

<a id="api-9dd106d8e31a0"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L80)

<a id="api-349cbbca3549a"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L72)

<a id="api-9e0c0a8eeea13"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L81)

<a id="api-dd41d4a350d4d"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L71)

<a id="api-24ad26b9d2e25"></a> **`atomic_init`**（`::testp`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3 * sizeof(X))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L80)

<a id="api-6436ff38356d3"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak_explicit.pass.cpp#L46)

<a id="api-95ab7258076b0"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak_explicit.pass.cpp#L62)

<a id="api-93cee17660b69"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L44)

<a id="api-f3603fdb20411"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L61)

<a id="api-e77746d7b9871"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong.pass.cpp#L41)

<a id="api-ff9d3b1cf20fd"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong.pass.cpp#L54)

<a id="api-f799883cd3a6b"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak.pass.cpp#L43)

<a id="api-8030c378d1767"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&a`, `t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak.pass.cpp#L56)

<a id="api-1fb6521c94d18"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_xor_explicit.pass.cpp#L39)

<a id="api-77b29d6fe2d5e"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_init.pass.cpp#L39)

<a id="api-8dd1de166fa43"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L48)

<a id="api-5d0b3e188793f"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L56)

<a id="api-0dd3bf59ceea1"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_exchange_explicit.pass.cpp#L39)

<a id="api-34dcd733be473"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or.pass.cpp#L39)

<a id="api-b6756ed7f9fb0"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load_explicit.pass.cpp#L39)

<a id="api-e399eca4d0fa9"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load.pass.cpp#L39)

<a id="api-13c70b18104cb"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and.pass.cpp#L39)

<a id="api-37db03856eb7b"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_exchange.pass.cpp#L39)

<a id="api-7f1151ce6338a"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_xor.pass.cpp#L39)

<a id="api-750d2de221b70"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or_explicit.pass.cpp#L39)

<a id="api-dfd93c34bfe4a"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and_explicit.pass.cpp#L39)

<a id="api-37dd181327cf0"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L48)

<a id="api-20bc61b4bbbae"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(1)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L56)

<a id="api-ada78a0940fd1"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_xor_explicit.pass.cpp#L47)

<a id="api-cc4cbab63d529"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L49)

<a id="api-09f3f7bf82a01"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L57)

<a id="api-5ba53b4c63129"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or.pass.cpp#L47)

<a id="api-f661889cfc61c"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and.pass.cpp#L47)

<a id="api-57bd38a39e6a2"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L48)

<a id="api-b20ae21c5304e"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L56)

<a id="api-35b90d0ea7b62"></a> **`atomic_init`**（`TestFn::operator()`）。为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步。实参 `&t`, `T(3)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_xor.pass.cpp#L47)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
