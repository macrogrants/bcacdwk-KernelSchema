# SM100 gemm · 操作数、布局与 tile 的绑定（3）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-73dd985e3c4f22c6"></a> `SM100_TMEM_LOAD_16dp64b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2315 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L2315-L2316)

<a id="binding-5ed55d9abc01b069"></a> `SM100_TMEM_LOAD_16dp64b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2351 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L2351-L2352)

<a id="binding-620ef865dbe34acd"></a> `SM100_TMEM_LOAD_16dp64b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2036 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L2036-L2037)

<a id="binding-b6cf7e007c4d35c8"></a> `SM100_TMEM_LOAD_16dp64b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2072 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L2072-L2073)

<a id="binding-3774e71b1f43e61c"></a> `SM100_TMEM_LOAD_16dp64b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2063 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L2063-L2064)

<a id="binding-53cd653a8817949b"></a> `SM100_TMEM_LOAD_16dp64b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2099 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L2099-L2100)

<a id="binding-c7e45aaa69109e34"></a> `SM100_TMEM_LOAD_32dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3836 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3836-L3837)

<a id="binding-0ec7444e997755af"></a> `SM100_TMEM_LOAD_32dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3872 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3872-L3873)

<a id="binding-15498314b808e62d"></a> `SM100_TMEM_LOAD_32dp32b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3954 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3954-L3955)

<a id="binding-de9475d0ced295bc"></a> `SM100_TMEM_LOAD_32dp32b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3989 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3989-L3990)

<a id="binding-4d0fad49f75be8da"></a> `SM100_TMEM_LOAD_32dp32b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3542 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3542-L3543)

<a id="binding-a7336661b0941242"></a> `SM100_TMEM_LOAD_32dp32b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3578 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3578-L3579)

<a id="binding-75f36d35e706f2e8"></a> `SM100_TMEM_LOAD_32dp32b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3575 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3575-L3576)

<a id="binding-ea64b81e634323a7"></a> `SM100_TMEM_LOAD_32dp32b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3611 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3611-L3612)

<a id="binding-fa9c64c26f39d44c"></a> `SM100_TMEM_LOAD_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3344 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3344-L3345)

<a id="binding-9890e5991d664b18"></a> `SM100_TMEM_LOAD_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3380 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3380-L3381)

<a id="binding-9e134b196ebd3e60"></a> `SM100_TMEM_LOAD_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3368 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3368-L3369)

<a id="binding-20de2059bc7aea93"></a> `SM100_TMEM_LOAD_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3404 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3404-L3405)

<a id="binding-b6b85285269c11e5"></a> `SM100_TMEM_LOAD_32dp32b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3392 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3392-L3393)

<a id="binding-3b781ffa0a6ba6ee"></a> `SM100_TMEM_LOAD_32dp32b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3428 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3428-L3429)

<a id="binding-cdb3c4f325c74a5d"></a> `SM100_TMEM_LOAD_32dp32b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3416 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3416-L3417)

<a id="binding-422a033a217d8735"></a> `SM100_TMEM_LOAD_32dp32b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3452 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3452-L3453)

<a id="binding-fa0cc5f65a87fb8d"></a> `SM100_TMEM_LOAD_32dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3608 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3608-L3609)

<a id="binding-9d7dfdbcee9d8ef2"></a> `SM100_TMEM_LOAD_32dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3644 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3644-L3645)

<a id="binding-895d3c28ddf82c10"></a> `SM100_TMEM_LOAD_32dp32b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3653 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3653-L3654)

<a id="binding-c73436396358d2f5"></a> `SM100_TMEM_LOAD_32dp32b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3689 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3689-L3690)

<a id="binding-cc0e07ca1060852c"></a> `SM100_TMEM_LOAD_32dp32b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3440 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3440-L3441)

<a id="binding-7ffb84d5fe6d8d51"></a> `SM100_TMEM_LOAD_32dp32b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3476 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3476-L3477)

<a id="binding-f29206dbc436755e"></a> `SM100_TMEM_LOAD_32dp32b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3464 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3464-L3465)

<a id="binding-8c0492dcfac8119c"></a> `SM100_TMEM_LOAD_32dp32b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3500 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3500-L3501)

<a id="binding-57ed426cf98a3b8c"></a> `SM100_TMEM_LOAD_32dp32b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3698 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3698-L3699)

<a id="binding-6d1fadec5e983b20"></a> `SM100_TMEM_LOAD_32dp32b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3734 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3734-L3735)

<a id="binding-ec63c0068277d279"></a> `SM100_TMEM_LOAD_32dp32b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3767 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3767-L3768)

<a id="binding-004b33e63eccc4be"></a> `SM100_TMEM_LOAD_32dp32b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3803 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3803-L3804)

<a id="binding-50e02cc7fcb99ac9"></a> `SM100_TMEM_LOAD_32dp32b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3488 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3488-L3489)

<a id="binding-8ab19926f0064093"></a> `SM100_TMEM_LOAD_32dp32b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3524 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3524-L3525)

<a id="binding-55cf73fcb756c993"></a> `SM100_TMEM_LOAD_32dp32b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3515 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L3515-L3516)

<a id="binding-1f9d1251a8a07736"></a> `SM100_TMEM_LOAD_32dp32b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3551 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L3551-L3552)

<a id="binding-39d3fabfc5aa89e0"></a> `SM100_TMEM_STORE_16dp128b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4925 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4925-L4926)

<a id="binding-be185dfcdd01119f"></a> `SM100_TMEM_STORE_16dp128b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4972 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4972-L4973)

<a id="binding-83e17c62b591cb94"></a> `SM100_TMEM_STORE_16dp128b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4970 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4970-L4971)

<a id="binding-968914a806c03418"></a> `SM100_TMEM_STORE_16dp128b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5017 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5017-L5018)

<a id="binding-93d9f93d87e65634"></a> `SM100_TMEM_STORE_16dp128b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4709 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4709-L4710)

<a id="binding-2ac60a0912379dd8"></a> `SM100_TMEM_STORE_16dp128b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4756 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4756-L4757)

<a id="binding-cccbef875b601343"></a> `SM100_TMEM_STORE_16dp128b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4733 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4733-L4734)

<a id="binding-00b13e0f8c6b2b22"></a> `SM100_TMEM_STORE_16dp128b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4780 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4780-L4781)

<a id="binding-b6e3bfb61eea5268"></a> `SM100_TMEM_STORE_16dp128b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4757 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4757-L4758)

<a id="binding-06ad5a315a640ee3"></a> `SM100_TMEM_STORE_16dp128b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4804 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4804-L4805)

<a id="binding-bb840526438dd9c8"></a> `SM100_TMEM_STORE_16dp128b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4781 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4781-L4782)

<a id="binding-bbe8b0a1e5573578"></a> `SM100_TMEM_STORE_16dp128b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4828 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4828-L4829)

<a id="binding-7d7788ca17412428"></a> `SM100_TMEM_STORE_16dp128b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5015 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5015-L5016)

<a id="binding-5fcfadbdd2c30ea3"></a> `SM100_TMEM_STORE_16dp128b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5062 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5062-L5063)

<a id="binding-ae1f580f99e2fa2a"></a> `SM100_TMEM_STORE_16dp128b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5084 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5084-L5085)

<a id="binding-5664df59f98de474"></a> `SM100_TMEM_STORE_16dp128b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5131 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5131-L5132)

<a id="binding-b5a94a58fa5882f3"></a> `SM100_TMEM_STORE_16dp128b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4805 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4805-L4806)

<a id="binding-1f2cf5c62b456363"></a> `SM100_TMEM_STORE_16dp128b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4852 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4852-L4853)

<a id="binding-374bf14e7cae9f3d"></a> `SM100_TMEM_STORE_16dp128b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4832 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4832-L4833)

<a id="binding-9a5ddb33daab6a3f"></a> `SM100_TMEM_STORE_16dp128b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4879 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4879-L4880)

<a id="binding-7d059428c82c53dc"></a> `SM100_TMEM_STORE_16dp128b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5153 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5153-L5154)

<a id="binding-80eea908aeca7433"></a> `SM100_TMEM_STORE_16dp128b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5200 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5200-L5201)

<a id="binding-8e20cac46a16ac80"></a> `SM100_TMEM_STORE_16dp128b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5270 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5270-L5271)

<a id="binding-351e1649481e71f6"></a> `SM100_TMEM_STORE_16dp128b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5317 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5317-L5318)

<a id="binding-72c72b8c2f04bf0c"></a> `SM100_TMEM_STORE_16dp128b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4859 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4859-L4860)

<a id="binding-62c9992cec0441c9"></a> `SM100_TMEM_STORE_16dp128b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4906 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4906-L4907)

<a id="binding-1411f0632da0f797"></a> `SM100_TMEM_STORE_16dp128b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4892 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4892-L4893)

<a id="binding-fe464c22f93df87e"></a> `SM100_TMEM_STORE_16dp128b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4939 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4939-L4940)

<a id="binding-1adca2d9aeb3c48f"></a> `SM100_TMEM_STORE_16dp256b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4337 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4337-L4338)

<a id="binding-075d40833181af27"></a> `SM100_TMEM_STORE_16dp256b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4384 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4384-L4385)

<a id="binding-04b84f0cd5b425bd"></a> `SM100_TMEM_STORE_16dp256b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4406 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4406-L4407)

<a id="binding-b33527bb7de2760b"></a> `SM100_TMEM_STORE_16dp256b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4453 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4453-L4454)

<a id="binding-7a41364b289bece7"></a> `SM100_TMEM_STORE_16dp256b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4079 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4079-L4080)

<a id="binding-baaf48b2220c693c"></a> `SM100_TMEM_STORE_16dp256b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4126 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4126-L4127)

<a id="binding-61bbfe034527ad51"></a> `SM100_TMEM_STORE_16dp256b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4103 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4103-L4104)

<a id="binding-6925632325bab08a"></a> `SM100_TMEM_STORE_16dp256b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4150 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4150-L4151)

<a id="binding-c6257ca16cfb73a7"></a> `SM100_TMEM_STORE_16dp256b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4127 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4127-L4128)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
