# SM100 copy · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-47eaf39f74086cad"></a> `SM100_LOAD_256bit_CACHE_NOALLOCATION`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint256_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，52 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L52-L53)

<a id="binding-aa886a11284b59a5"></a> `SM100_STORE_256bit_CACHE_NOALLOCATION`。D 结果的寄存器接口采用 1 个 `uint256_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，72 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L72-L73)

<a id="binding-0f258f7a79b8cee4"></a> `SM100_SU4_DU8x16_x1_LDSM_N`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，162 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L162-L163)

<a id="binding-e1af6476a6b5b800"></a> `SM100_SU4_DU8x16_x2_LDSM_N`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，206 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L206-L207)

<a id="binding-7e8be6b78879e2af"></a> `SM100_SU4_DU8x16_x4_LDSM_N`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，250 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L250-L251)

<a id="binding-7032b713744c7e16"></a> `SM100_SU6_DU8x16_x1_LDSM_N`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，184 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L184-L185)

<a id="binding-acca88c8e8cc70ad"></a> `SM100_SU6_DU8x16_x2_LDSM_N`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，228 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L228-L229)

<a id="binding-69b8d119ed957960"></a> `SM100_SU6_DU8x16_x4_LDSM_N`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，272 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L272-L273)

<a id="binding-56e0d472eec4ba2d"></a> `SM100_TMEM_LOAD_16dp128b16x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1466 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1466-L1467)

<a id="binding-a5da30939b71320f"></a> `SM100_TMEM_LOAD_16dp128b16x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1511 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1511-L1512)

<a id="binding-a82b0bb00e711bc2"></a> `SM100_TMEM_LOAD_16dp128b1x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1250 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1250-L1251)

<a id="binding-d02af2aef820d9d0"></a> `SM100_TMEM_LOAD_16dp128b1x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1274 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1274-L1275)

<a id="binding-8d987cc00d5867de"></a> `SM100_TMEM_LOAD_16dp128b2x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1298 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1298-L1299)

<a id="binding-82fd3baf6f8a820d"></a> `SM100_TMEM_LOAD_16dp128b2x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1322 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1322-L1323)

<a id="binding-d2fa1640137e2aac"></a> `SM100_TMEM_LOAD_16dp128b32x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1556 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1556-L1557)

<a id="binding-379f0c21eb2804ae"></a> `SM100_TMEM_LOAD_16dp128b32x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1625 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1625-L1626)

<a id="binding-a3cc2338a397b9ef"></a> `SM100_TMEM_LOAD_16dp128b4x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1346 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1346-L1347)

<a id="binding-a087f17449b5b9e1"></a> `SM100_TMEM_LOAD_16dp128b4x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1373 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1373-L1374)

<a id="binding-1a82780644d00a13"></a> `SM100_TMEM_LOAD_16dp128b64x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1694 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1694-L1695)

<a id="binding-48e04eb18668c95b"></a> `SM100_TMEM_LOAD_16dp128b64x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1811 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1811-L1812)

<a id="binding-e329efa7d7603251"></a> `SM100_TMEM_LOAD_16dp128b8x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1400 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1400-L1401)

<a id="binding-32d3ec98ac2a15a1"></a> `SM100_TMEM_LOAD_16dp128b8x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1433 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1433-L1434)

<a id="binding-85a787c5f30896f1"></a> `SM100_TMEM_LOAD_16dp256b16x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，878 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L878-L879)

<a id="binding-b2a7960bdde5a096"></a> `SM100_TMEM_LOAD_16dp256b16x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，947 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L947-L948)

<a id="binding-766bb7ece55451eb"></a> `SM100_TMEM_LOAD_16dp256b1x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，620 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L620-L621)

<a id="binding-719a3936667eb21a"></a> `SM100_TMEM_LOAD_16dp256b1x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，644 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L644-L645)

<a id="binding-8e62ea1a9c6a16e4"></a> `SM100_TMEM_LOAD_16dp256b2x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，668 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L668-L669)

<a id="binding-3b582393314802dc"></a> `SM100_TMEM_LOAD_16dp256b2x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，695 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L695-L696)

<a id="binding-7270bc15965064a9"></a> `SM100_TMEM_LOAD_16dp256b32x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1016 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1016-L1017)

<a id="binding-9621e62d62604fd0"></a> `SM100_TMEM_LOAD_16dp256b32x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1133 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1133-L1134)

<a id="binding-73ff54b05d23496b"></a> `SM100_TMEM_LOAD_16dp256b4x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，722 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L722-L723)

<a id="binding-805fe56d7b82e7b1"></a> `SM100_TMEM_LOAD_16dp256b4x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，755 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L755-L756)

<a id="binding-61854f19c5aad612"></a> `SM100_TMEM_LOAD_16dp256b8x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，788 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L788-L789)

<a id="binding-7b438efceb30e58f"></a> `SM100_TMEM_LOAD_16dp256b8x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，833 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L833-L834)

<a id="binding-f639347f1e233887"></a> `SM100_TMEM_LOAD_16dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3146 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3146-L3147)

<a id="binding-57309df1aca78ff2"></a> `SM100_TMEM_LOAD_16dp32b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3263 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3263-L3264)

<a id="binding-9de1264c11b8c12d"></a> `SM100_TMEM_LOAD_16dp32b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2852 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2852-L2853)

<a id="binding-d87096848f28b8b8"></a> `SM100_TMEM_LOAD_16dp32b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2885 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2885-L2886)

<a id="binding-c52b0fbc95333f21"></a> `SM100_TMEM_LOAD_16dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2654 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2654-L2655)

<a id="binding-6dca2cd1aed8f3f0"></a> `SM100_TMEM_LOAD_16dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2678 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2678-L2679)

<a id="binding-f31bbb9789ab17c2"></a> `SM100_TMEM_LOAD_16dp32b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2702 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2702-L2703)

<a id="binding-81bce111483ab139"></a> `SM100_TMEM_LOAD_16dp32b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2726 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2726-L2727)

<a id="binding-4d140c74e4ae1984"></a> `SM100_TMEM_LOAD_16dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2918 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2918-L2919)

<a id="binding-2143f88aaa2d3ef1"></a> `SM100_TMEM_LOAD_16dp32b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2963 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2963-L2964)

<a id="binding-2eca0fa2f567bc1f"></a> `SM100_TMEM_LOAD_16dp32b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2750 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2750-L2751)

<a id="binding-b8119f2b29f09e63"></a> `SM100_TMEM_LOAD_16dp32b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2774 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2774-L2775)

<a id="binding-2b9fe961627a7e17"></a> `SM100_TMEM_LOAD_16dp32b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3008 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3008-L3009)

<a id="binding-3672509912e20713"></a> `SM100_TMEM_LOAD_16dp32b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3077 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3077-L3078)

<a id="binding-140b34ef36095374"></a> `SM100_TMEM_LOAD_16dp32b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2798 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2798-L2799)

<a id="binding-f13b9fef8bcfdf89"></a> `SM100_TMEM_LOAD_16dp32b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2825 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2825-L2826)

<a id="binding-da75bf584232750e"></a> `SM100_TMEM_LOAD_16dp64b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2420 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2420-L2421)

<a id="binding-986765b207166461"></a> `SM100_TMEM_LOAD_16dp64b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2537 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2537-L2538)

<a id="binding-5664a51cf628e1b2"></a> `SM100_TMEM_LOAD_16dp64b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2126 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2126-L2127)

<a id="binding-3d199a658bfffdb3"></a> `SM100_TMEM_LOAD_16dp64b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2159 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2159-L2160)

<a id="binding-061d55f409da69a9"></a> `SM100_TMEM_LOAD_16dp64b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1928 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1928-L1929)

<a id="binding-e73d60cb027a8562"></a> `SM100_TMEM_LOAD_16dp64b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1952 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1952-L1953)

<a id="binding-3d4786d8370f8836"></a> `SM100_TMEM_LOAD_16dp64b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1976 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L1976-L1977)

<a id="binding-a8e3146cf6f9f683"></a> `SM100_TMEM_LOAD_16dp64b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2000 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2000-L2001)

<a id="binding-f14b723a6ee6a6f0"></a> `SM100_TMEM_LOAD_16dp64b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2192 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2192-L2193)

<a id="binding-af464feb19397d75"></a> `SM100_TMEM_LOAD_16dp64b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2237 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2237-L2238)

<a id="binding-8b1ac2bfda728a29"></a> `SM100_TMEM_LOAD_16dp64b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2024 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2024-L2025)

<a id="binding-7f9fc77070c6abaf"></a> `SM100_TMEM_LOAD_16dp64b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2048 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2048-L2049)

<a id="binding-e230f2dcc7c63a0f"></a> `SM100_TMEM_LOAD_16dp64b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2282 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2282-L2283)

<a id="binding-835b31e1ef86f5ad"></a> `SM100_TMEM_LOAD_16dp64b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2351 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2351-L2352)

<a id="binding-b45de9fe246b455f"></a> `SM100_TMEM_LOAD_16dp64b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2072 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2072-L2073)

<a id="binding-bb2eda042b01388a"></a> `SM100_TMEM_LOAD_16dp64b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2099 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L2099-L2100)

<a id="binding-efb961ceb3ffd60b"></a> `SM100_TMEM_LOAD_32dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3872 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3872-L3873)

<a id="binding-84a7730b9c2d502e"></a> `SM100_TMEM_LOAD_32dp32b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3989 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3989-L3990)

<a id="binding-d87d3af9fcd61686"></a> `SM100_TMEM_LOAD_32dp32b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3578 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3578-L3579)

<a id="binding-2ac48c021ae65903"></a> `SM100_TMEM_LOAD_32dp32b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3611 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3611-L3612)

<a id="binding-380a67892e4d3142"></a> `SM100_TMEM_LOAD_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3380 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3380-L3381)

<a id="binding-39e2270b5097424d"></a> `SM100_TMEM_LOAD_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3404 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3404-L3405)

<a id="binding-91d0da320f68fb0d"></a> `SM100_TMEM_LOAD_32dp32b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3428 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3428-L3429)

<a id="binding-848ce656240a5b93"></a> `SM100_TMEM_LOAD_32dp32b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3452 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3452-L3453)

<a id="binding-f46a7ad4e78faada"></a> `SM100_TMEM_LOAD_32dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3644 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3644-L3645)

[返回SM100 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
