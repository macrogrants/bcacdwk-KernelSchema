# PORTABLE primitives · 编译时的形状与类型条件（21）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## test_platform.pass · `::test`

<a id="gate-2234e7a31eca144b"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须不同于 `0`。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L87)

<a id="gate-2c70237b99ea0593"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须不同于 `0`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L90)

<a id="gate-6b24b403e457e00c"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须不同于 `0`。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L93)

<a id="gate-18f431f8dd054051"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须不同于 `0`。 [cccl@87686768 第 254 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L254)

<a id="gate-edf12dbc46e746bd"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须不同于 `0`。 [cccl@87686768 第 257 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L257)

<a id="gate-3143fda8406a4d28"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须不同于 `0`。 [cccl@87686768 第 260 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L260)

<a id="gate-01afaacb4a72dac8"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L54)

<a id="gate-608d3f2d7e0b5401"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L83)

<a id="gate-3c2fa6bdc8561a5f"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L86)

<a id="gate-f5216ea70304c579"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L91)

<a id="gate-9f559dd9ef7cf12b"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L94)

<a id="gate-9c8d0aa42b22a8de"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L225)

<a id="gate-4173f1371375f70e"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L250)

<a id="gate-9e33bc8e27ada30b"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 253 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L253)

<a id="gate-91d7c5462c572c84"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L258)

<a id="gate-072379f514cc83b7"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `0`。 [cccl@87686768 第 261 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L261)

<a id="gate-d4d34a38096b3f64"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `500`。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L81)

<a id="gate-ece47b7201ddd9c1"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `500`。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L223)

<a id="gate-3fd4f856025a6b94"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `500`。 [cccl@87686768 第 248 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L248)

<a id="gate-3bb9bc404ed77c37"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `520`。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L79)

<a id="gate-c77095d9b9525574"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `520`。 [cccl@87686768 第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L221)

<a id="gate-9834f356233060dc"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `520`。 [cccl@87686768 第 246 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L246)

<a id="gate-be0af44cf24504b0"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `530`。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L77)

<a id="gate-b362b5493d97bfb9"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `530`。 [cccl@87686768 第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L219)

<a id="gate-66f87af6ae699f51"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `530`。 [cccl@87686768 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L244)

<a id="gate-bdeee0359b3f8baa"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `600`。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L75)

<a id="gate-bdec559d403f7c8d"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `600`。 [cccl@87686768 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L217)

<a id="gate-c7323028b8e3fcf5"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `600`。 [cccl@87686768 第 242 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L242)

<a id="gate-10466ba567f42ce9"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `610`。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L73)

<a id="gate-5ab69411579a4587"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `610`。 [cccl@87686768 第 215 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L215)

<a id="gate-0118d6013339aea8"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `610`。 [cccl@87686768 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L240)

<a id="gate-32ed0468457235cb"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `620`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L71)

<a id="gate-b30009c7630bfa4b"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `620`。 [cccl@87686768 第 213 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L213)

<a id="gate-112d44aef0c3a9e4"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `620`。 [cccl@87686768 第 238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L238)

<a id="gate-507dd0cbfceb3b1e"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `700`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L69)

<a id="gate-9415dcc0f391aaa9"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `700`。 [cccl@87686768 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L211)

<a id="gate-ef8626c32b80293e"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `700`。 [cccl@87686768 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L236)

<a id="gate-fe37d97efca3e9a5"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `720`。 [cccl@87686768 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L67)

<a id="gate-fa2dbf9697c7ff44"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `720`。 [cccl@87686768 第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L209)

<a id="gate-cfa967bc79e23ebd"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `720`。 [cccl@87686768 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L234)

<a id="gate-06e33c4f7172e0d5"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `750`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L65)

<a id="gate-cf94c2fcbc71326c"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `750`。 [cccl@87686768 第 207 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L207)

<a id="gate-ae598ce93c05350f"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `750`。 [cccl@87686768 第 232 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L232)

<a id="gate-220b835f422e2c51"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `800`。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L63)

<a id="gate-0832d491383de316"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `800`。 [cccl@87686768 第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L205)

<a id="gate-cbe459875c1b5c05"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `800`。 [cccl@87686768 第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L230)

<a id="gate-ad730a41108e289c"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `860`。 [cccl@87686768 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L61)

<a id="gate-527aa32bbcff7a40"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `870`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L59)

<a id="gate-7b458da0d1a27f08"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 必须等于 `arch_val`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L97)

<a id="gate-530493eb9427b387"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`arch_val` 必须等于 `arch_val`。 [cccl@87686768 第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L264)

<a id="gate-4037ed94b9c51b92"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `500`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L52)

<a id="gate-d58f489d0fbab9ab"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `520`。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L50)

<a id="gate-bbc7f7ca82645fa0"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `530`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L48)

<a id="gate-dd844db319d69a6f"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `600`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L46)

<a id="gate-a8628e8e160282f4"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `610`。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L44)

<a id="gate-70cd49aa111201a5"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `620`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L42)

<a id="gate-4328e0a080d12b4d"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `700`。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L40)

<a id="gate-545609119e52a898"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `720`。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L38)

<a id="gate-0a8147990caf3667"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `750`。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L36)

<a id="gate-0d4babf28622995c"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `800`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L34)

<a id="gate-0c82b24c4a8849e6"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `860`。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L32)

<a id="gate-72954cd3f3a49490"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)` 生效时，`arch_val` 最小为 `870`。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L30)

<a id="gate-8b50b3b6aee833b4"></a> 当 `编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(CLANG) &#124;&#124; TEST_COMPILER(NVRTC)，编译分支 TEST_CUDA_COMPILER(NVHPC)，前项的 else 分支` 生效时，`nv::target::detail::toint(NV_TARGET_MINIMUM_SM_SELECTOR)` 必须等于 `(__CUDA_ARCH__ / 10)`。 [cccl@87686768 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/test_platform.pass.cpp#L273)

## test_resource · `test_resource`

<a id="gate-13167142190663a2"></a> `big_resource 的字节数` 必须大于 `cuda::__default_small_object_size`。 [cccl@87686768 第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/test_resource.cuh#L230)

<a id="gate-bea78b98a44e43ce"></a> `small_resource 的字节数` 最大为 `cuda::__default_small_object_size`。 [cccl@87686768 第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/test_resource.cuh#L231)

## test_util · `::get_type_info`

<a id="gate-0764fe5d8b440c6a"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 213 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_util.h#L213)

## test_visit · `S2`

<a id="gate-126e688a71aab456"></a> `cudax_async::structured_binding_size<S0>` 必须等于 `0`。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_visit.cu#L29)

<a id="gate-9fb448372ff833e1"></a> `cudax_async::structured_binding_size<S1>` 必须等于 `1`。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_visit.cu#L30)

<a id="gate-d716da8a57fa6b72"></a> `cudax_async::structured_binding_size<S2>` 必须等于 `2`。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_visit.cu#L31)

## thread_hierarchy · `::may_sync_impl`

<a id="gate-e9d41504bd2d911b"></a> `Idx` 必须小于 `sizeof...(spec) / 2`。 [cccl@87686768 第 391 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L391)

## thread_hierarchy · `inner_t`

<a id="gate-32710330286cb727"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()` 生效时，`h.static_width(0)` 必须等于 `0`。 [cccl@87686768 第 431 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L431)

<a id="gate-2ac991513000d0cf"></a> 当 `编译分支 UNITTESTED_FILE，编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()` 生效时，`h.static_width(1)` 必须等于 `0`。 [cccl@87686768 第 432 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L432)

## thread_hierarchy · `thread_hierarchy`

<a id="gate-2c55ce09a51bca72"></a> `decltype(x)`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L58)

<a id="gate-22e2bf3c9ac02422"></a> `decltype(y)`、`size_t` 必须满足“类型相同”。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L59)

## three_way_partition · `device_three_way_partition_policy`

<a id="gate-38e458d2ec630d8e"></a> `OffsetT 的字节数` 必须等于 `cuda::std::int64_t 的字节数`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/three_way_partition.cu#L46)

<a id="gate-c7341b5e5f2f3478"></a> `cub::detail::choose_signed_offset<OffsetT>::type`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/three_way_partition.cu#L42)

## tiled_partition · `tiled_partition`

<a id="gate-95f0d82c247e889e"></a> `tile_size` 必须大于 `0`。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/tiled_partition.cuh#L126)

## tma · `::get_tensor_map_dtype`

<a id="gate-656a7705a443bae4"></a> 当 `条件分支 (std::is_same_v<T, __half>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16>)，前项的 else 分支，条件分支 (std::is_same_v<T, float>)，前项的 else 分支` 生效时，`T`、`void` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 26 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/tma.cuh#L26)

## tma · `::loadAsync`

<a id="gate-a5228b3f99e5df8f"></a> 当 `条件分支 (nbDims == 1)，前项的 else 分支，条件分支 (nbDims == 2)，前项的 else 分支，条件分支 (nbDims == 3)，前项的 else 分支，条件分支 (nbDims == 4)，前项的 else 分支，条件分支 (nbDims == 5)，前项的 else 分支` 生效时，同时满足：（`nbDims` 最小为 `1`）；（`nbDims` 最大为 `5`）。 [flashinfer@0cb2bc9b 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L126)

<a id="gate-0e2b47ec1c39769c"></a> 当 `条件分支 (nbDims == 1)，前项的 else 分支，条件分支 (nbDims == 2)，前项的 else 分支，条件分支 (nbDims == 3)，前项的 else 分支，条件分支 (nbDims == 4)，前项的 else 分支，条件分支 (nbDims == 5)，前项的 else 分支` 生效时，同时满足：（`nbDims` 最小为 `1`）；（`nbDims` 最大为 `5`）。 [flashinfer@0cb2bc9b 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L183)

## tma · `::storeAsync`

<a id="gate-b428f6fbf9af7d6f"></a> 当 `条件分支 (nbDims == 1)，前项的 else 分支，条件分支 (nbDims == 2)，前项的 else 分支，条件分支 (nbDims == 3)，前项的 else 分支，条件分支 (nbDims == 4)，前项的 else 分支，条件分支 (nbDims == 5)，前项的 else 分支` 生效时，同时满足：（`nbDims` 最小为 `1`）；（`nbDims` 最大为 `5`）。 [flashinfer@0cb2bc9b 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L235)

<a id="gate-493b48c200054d9d"></a> 当 `条件分支 (nbWords == 1)，前项的 else 分支，条件分支 (nbWords == 2)，前项的 else 分支，条件分支 (nbWords == 4)，前项的 else 分支` 生效时，以下任选一项：（`nbWords` 必须等于 `1`）；（`nbWords` 必须等于 `2`）；（`nbWords` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L302)

## tma · `::wait_and_repack_tmp_to_dst`

<a id="gate-26ea39cd88f16680"></a> 当 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900` 生效时，`kElemsPerThread * T 的字节数` 必须等于 `16`。 [ffpa-attn@3f960c61 第 254 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/tma.cuh#L254)

## topk · `::FilteredTopKUnifiedKernel`

<a id="gate-fd092ed844cf5e8b"></a> 当 `编译分支 FLASHINFER_TOPK_CUH_` 生效时，`BLOCK_SIZE` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 2343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2343)

<a id="gate-874fc605b996c2e6"></a> 当 `编译分支 FLASHINFER_TOPK_CUH_，条件分支 (topk == 0)，前项的 else 分支，条件分支 (NUM_ROUNDS == 1)，前项的 else 分支，条件分支 (s_refine_overflow)` 生效时，`OrderedType 的字节数` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 2763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2763)

## topk · `::RadixGroupResetStateLastCTA`

<a id="gate-531c6ba29cee6795"></a> 当 `编译分支 FLASHINFER_TOPK_CUH_，条件分支 (s_is_last_cta)，条件分支 (det_scratch != nullptr)` 生效时，`RadixDeterministicCollectScratch 的字节数 % uint32_t 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L225)

## traits · `U`

<a id="gate-6f97899024580918"></a> `array_tuple<size_t`、`3>, ::std::tuple<size_t, size_t, size_t>` 必须满足“类型相同”。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/traits.cuh#L241)

## traits · `check_initialization::from`

<a id="gate-351337832279d8d7"></a> `count_convertibilty<T>` 必须等于 `1`。 [cccl@87686768 第 427 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/traits.cuh#L427)

<a id="gate-ff48bc71a2a28e38"></a> `count_convertibilty<T>` 必须大于 `0`。 [cccl@87686768 第 425 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/traits.cuh#L425)

## transform · `::cccl_device_binary_transform_build_ex`

<a id="gate-c7b06438b968a494"></a> `device_transform_policy()(::cuda::arch_id{{CUB_PTX_ARCH / 10}})` 必须等于 `{12}`。 [cccl@87686768 第 457 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/transform.cu#L457)

## transform · `::cccl_device_unary_transform_build_ex`

<a id="gate-3447911296644373"></a> `device_transform_policy()(::cuda::arch_id{{CUB_PTX_ARCH / 10}})` 必须等于 `{9}`。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/transform.cu#L258)

## transform · `device_transform_policy`

<a id="gate-3898fb61a083a386"></a> `cub::detail::choose_signed_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/transform.cu#L47)

## trmm · `::compute_trmm`

<a id="gate-4f246e01619766ac"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm.h#L84)

<a id="gate-53862deeb39be0d4"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm.h#L77)

<a id="gate-bf8157f57f8edb50"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm.h#L81)

## trmm · `::operator()`

<a id="gate-eab3f2671feeb0fe"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm.h#L201)

## trmm_complex · `::compute_trmm_complex`

<a id="gate-dbf30b99ba0b0d47"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L85)

<a id="gate-ae4e8bfbb6f66986"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L78)

<a id="gate-9e96e3cdbaf35933"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L82)

## trmm_complex · `::operator()`

<a id="gate-1863cccde5a8436f"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L213)

<a id="gate-6b19da5530b56ca0"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L245)

## trtllm_alltoall · `::computeSendRecvIndicesKernel`

<a id="gate-82559ef5617647ae"></a> 以下任选一项：（`kThreadsGroupSize` 必须等于 `1`）；（`kThreadsGroupSize` 必须等于 `2`）；（`kThreadsGroupSize` 必须等于 `4`）；（`kThreadsGroupSize` 必须等于 `8`）；（`kThreadsGroupSize` 必须等于 `16`）；（`kThreadsGroupSize` 必须等于 `32`）。 [flashinfer@0cb2bc9b 第 749 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L749)

## trtllm_alltoall · `::computeSendRecvRankCountKernel`

<a id="gate-65f7bc77c96d6ee6"></a> 以下任选一项：（`kThreadsGroupSize` 必须等于 `1`）；（`kThreadsGroupSize` 必须等于 `2`）；（`kThreadsGroupSize` 必须等于 `4`）；（`kThreadsGroupSize` 必须等于 `8`）；（`kThreadsGroupSize` 必须等于 `16`）；（`kThreadsGroupSize` 必须等于 `32`）。 [flashinfer@0cb2bc9b 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L589)

## trtllm_alltoall · `AllToAllChannelCommunicatorBase`

<a id="gate-d463f70cc46021ea"></a> `GROUP_COUNT_PER_BLOCK` 最大为 `8`。 [flashinfer@0cb2bc9b 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L65)

## trtllm_alltoall_prepare · `::allToAllMetadata`

<a id="gate-613fd97f0956f115"></a> 当 `条件分支 (topK % 4 == 0)` 生效时，`PipelineConfig::PACKET_SIZE_IN_U64 * PipelineConfig::PACKET_PER_STEP * STEP_DEPTH` 最大为 `FIFO_SIZE_IN_U64`。 [flashinfer@0cb2bc9b 第 587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L587)

<a id="gate-a3582f3e964d826b"></a> 当 `条件分支 (topK % 4 == 0)，前项的 else 分支` 生效时，`PipelineConfig::PACKET_SIZE_IN_U64 * PipelineConfig::PACKET_PER_STEP * STEP_DEPTH` 最大为 `FIFO_SIZE_IN_U64`。 [flashinfer@0cb2bc9b 第 597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L597)

## trtllm_fused_moe_dev_kernel · `::convertSfCommon`

<a id="gate-ff66ca80db7d58d6"></a> `VecType 的字节数` 必须等于 `VecSize`。 [flashinfer@0cb2bc9b 第 490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L490)

## trtllm_fused_moe_dev_kernel · `::finalizeKernelVecLoad`

<a id="gate-cdb055863f908c6e"></a> 以下任选一项：（`TopKUnrollFactor` 必须等于 `1`）；（`TopKUnrollFactor` 必须等于 `2`）；（`TopKUnrollFactor` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L804)

## trtllm_fused_moe_routing_custom · `::routingIndicesBlockKernel`

<a id="gate-d07f13221c72969d"></a> `MaxNumExperts` 可被 `NumThreadsBlock` 整除。 [flashinfer@0cb2bc9b 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L60)

## trtllm_fused_moe_routing_custom · `::routingIndicesBlockScoresKernel`

<a id="gate-e30b41d1411f7afb"></a> `NumChunks` 最大为 `64`。 [flashinfer@0cb2bc9b 第 875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L875)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
