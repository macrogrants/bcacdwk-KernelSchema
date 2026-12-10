# SM100 gemm · 操作数、布局与 tile 的绑定（4）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-f3facb57a846046c"></a> `SM100_TMEM_STORE_16dp256b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4174 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4174-L4175)

<a id="binding-1bebcd178e089ce1"></a> `SM100_TMEM_STORE_16dp256b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4154 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4154-L4155)

<a id="binding-3749ba74a0966101"></a> `SM100_TMEM_STORE_16dp256b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4201 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4201-L4202)

<a id="binding-19944bb3dadf08a6"></a> `SM100_TMEM_STORE_16dp256b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4475 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4475-L4476)

<a id="binding-607b1cad97fc5f2c"></a> `SM100_TMEM_STORE_16dp256b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4522 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4522-L4523)

<a id="binding-d9bb6fcecbd7a3de"></a> `SM100_TMEM_STORE_16dp256b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4592 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4592-L4593)

<a id="binding-b3a41cc7f53e43a3"></a> `SM100_TMEM_STORE_16dp256b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4639 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4639-L4640)

<a id="binding-374dcae97c2d1bb5"></a> `SM100_TMEM_STORE_16dp256b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4181 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4181-L4182)

<a id="binding-87e1f8f323229a6c"></a> `SM100_TMEM_STORE_16dp256b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4228 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4228-L4229)

<a id="binding-ca319ba38b68d6bb"></a> `SM100_TMEM_STORE_16dp256b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4214 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4214-L4215)

<a id="binding-b1effc81c7cea9b6"></a> `SM100_TMEM_STORE_16dp256b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4261 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4261-L4262)

<a id="binding-b66b823ece5d6a24"></a> `SM100_TMEM_STORE_16dp256b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4247 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4247-L4248)

<a id="binding-d3d890476f440875"></a> `SM100_TMEM_STORE_16dp256b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4294 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4294-L4295)

<a id="binding-790c1f0da28915be"></a> `SM100_TMEM_STORE_16dp256b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4292 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L4292-L4293)

<a id="binding-6bc654ef3a0beb91"></a> `SM100_TMEM_STORE_16dp256b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4339 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L4339-L4340)

<a id="binding-93f51d6627ae6be3"></a> `SM100_TMEM_STORE_16dp32b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6605 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6605-L6606)

<a id="binding-c62531246d8b9e45"></a> `SM100_TMEM_STORE_16dp32b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6652 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6652-L6653)

<a id="binding-cb99210ef1604980"></a> `SM100_TMEM_STORE_16dp32b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6722 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6722-L6723)

<a id="binding-7ad122239c831042"></a> `SM100_TMEM_STORE_16dp32b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6769 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6769-L6770)

<a id="binding-3eddc6dc4d5f149f"></a> `SM100_TMEM_STORE_16dp32b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6311 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6311-L6312)

<a id="binding-adfbd87382483aff"></a> `SM100_TMEM_STORE_16dp32b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6358 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6358-L6359)

<a id="binding-08645a3db3477660"></a> `SM100_TMEM_STORE_16dp32b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6344 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6344-L6345)

<a id="binding-f9d90cb329abefe0"></a> `SM100_TMEM_STORE_16dp32b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6391 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6391-L6392)

<a id="binding-94764cf939273ee3"></a> `SM100_TMEM_STORE_16dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6113 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6113-L6114)

<a id="binding-d2e6b6b87624cace"></a> `SM100_TMEM_STORE_16dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6160 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6160-L6161)

<a id="binding-e811399b5c52e051"></a> `SM100_TMEM_STORE_16dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6137 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6137-L6138)

<a id="binding-2b49b709cc8410d4"></a> `SM100_TMEM_STORE_16dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6184 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6184-L6185)

<a id="binding-c1ad7a6d5799dfc9"></a> `SM100_TMEM_STORE_16dp32b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6161 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6161-L6162)

<a id="binding-aa4a085f7b8d4b32"></a> `SM100_TMEM_STORE_16dp32b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6208 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6208-L6209)

<a id="binding-b906c8eeb6df6f51"></a> `SM100_TMEM_STORE_16dp32b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6185 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6185-L6186)

<a id="binding-6801cdd8918e88b2"></a> `SM100_TMEM_STORE_16dp32b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6232 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6232-L6233)

<a id="binding-e366e0c94c5b849f"></a> `SM100_TMEM_STORE_16dp32b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6377 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6377-L6378)

<a id="binding-6c734037e2683db4"></a> `SM100_TMEM_STORE_16dp32b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6424 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6424-L6425)

<a id="binding-b36548d576e53e1a"></a> `SM100_TMEM_STORE_16dp32b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6422 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6422-L6423)

<a id="binding-718f3960f98d5bf8"></a> `SM100_TMEM_STORE_16dp32b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6469 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6469-L6470)

<a id="binding-3d456cfcbf17d38a"></a> `SM100_TMEM_STORE_16dp32b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6209 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6209-L6210)

<a id="binding-dc154914497cc084"></a> `SM100_TMEM_STORE_16dp32b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6256 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6256-L6257)

<a id="binding-5eb6026224233821"></a> `SM100_TMEM_STORE_16dp32b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6233 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6233-L6234)

<a id="binding-11de9911b0775dcc"></a> `SM100_TMEM_STORE_16dp32b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6280 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6280-L6281)

<a id="binding-2c125ef3cbe50450"></a> `SM100_TMEM_STORE_16dp32b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6467 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6467-L6468)

<a id="binding-5432c490fac70e44"></a> `SM100_TMEM_STORE_16dp32b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6514 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6514-L6515)

<a id="binding-f99b203f01965082"></a> `SM100_TMEM_STORE_16dp32b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6536 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6536-L6537)

<a id="binding-de4134de8fabf268"></a> `SM100_TMEM_STORE_16dp32b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6583 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6583-L6584)

<a id="binding-0eb23de15aaa9f3d"></a> `SM100_TMEM_STORE_16dp32b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6257 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6257-L6258)

<a id="binding-77cb84f4831692be"></a> `SM100_TMEM_STORE_16dp32b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6304 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6304-L6305)

<a id="binding-8c16c1fbc4771ce1"></a> `SM100_TMEM_STORE_16dp32b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6284 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6284-L6285)

<a id="binding-fd69d811e045b0bd"></a> `SM100_TMEM_STORE_16dp32b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6331 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6331-L6332)

<a id="binding-7c3ffed63d40fe27"></a> `SM100_TMEM_STORE_16dp64b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5879 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5879-L5880)

<a id="binding-6b98cab7acdf54b7"></a> `SM100_TMEM_STORE_16dp64b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5926 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5926-L5927)

<a id="binding-85c3dfaf5873da6b"></a> `SM100_TMEM_STORE_16dp64b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5996 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5996-L5997)

<a id="binding-3c5e6721a75a09ba"></a> `SM100_TMEM_STORE_16dp64b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6043 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6043-L6044)

<a id="binding-4db889ed6e35c621"></a> `SM100_TMEM_STORE_16dp64b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5585 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5585-L5586)

<a id="binding-f899254af0b2e0cd"></a> `SM100_TMEM_STORE_16dp64b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5632 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5632-L5633)

<a id="binding-7288c0804cfa5a8e"></a> `SM100_TMEM_STORE_16dp64b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5618 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5618-L5619)

<a id="binding-4a48fec7e7bbe77d"></a> `SM100_TMEM_STORE_16dp64b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5665 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5665-L5666)

<a id="binding-651d44640ce405f5"></a> `SM100_TMEM_STORE_16dp64b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5387 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5387-L5388)

<a id="binding-c8e2560cdc4fdc56"></a> `SM100_TMEM_STORE_16dp64b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5434 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5434-L5435)

<a id="binding-4563b191765453a6"></a> `SM100_TMEM_STORE_16dp64b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5411 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5411-L5412)

<a id="binding-991f878cf1720079"></a> `SM100_TMEM_STORE_16dp64b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5458 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5458-L5459)

<a id="binding-34c280f2ebd59597"></a> `SM100_TMEM_STORE_16dp64b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5435 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5435-L5436)

<a id="binding-225e06d58f181a6b"></a> `SM100_TMEM_STORE_16dp64b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5482 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5482-L5483)

<a id="binding-549b11d47ae3c959"></a> `SM100_TMEM_STORE_16dp64b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5459 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5459-L5460)

<a id="binding-7b97aadd8ad28d24"></a> `SM100_TMEM_STORE_16dp64b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5506 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5506-L5507)

<a id="binding-4f097c727dd2ac5f"></a> `SM100_TMEM_STORE_16dp64b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5651 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5651-L5652)

<a id="binding-c4d4d3cd3cfdfb87"></a> `SM100_TMEM_STORE_16dp64b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5698 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5698-L5699)

<a id="binding-00b81f80b1760a69"></a> `SM100_TMEM_STORE_16dp64b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5696 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5696-L5697)

<a id="binding-e7a3161ef2660cc9"></a> `SM100_TMEM_STORE_16dp64b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5743 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5743-L5744)

<a id="binding-71ff36b2617247dc"></a> `SM100_TMEM_STORE_16dp64b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5483 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5483-L5484)

<a id="binding-b2a37fef7135a0dd"></a> `SM100_TMEM_STORE_16dp64b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5530 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5530-L5531)

<a id="binding-76419190b5dc3f06"></a> `SM100_TMEM_STORE_16dp64b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5507 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5507-L5508)

<a id="binding-1ee2792d92e8daf6"></a> `SM100_TMEM_STORE_16dp64b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5554 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5554-L5555)

<a id="binding-60a456f0f2ae0e82"></a> `SM100_TMEM_STORE_16dp64b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5741 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5741-L5742)

<a id="binding-51cb7e278479f350"></a> `SM100_TMEM_STORE_16dp64b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5788 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5788-L5789)

<a id="binding-d39f44c37cd8ff79"></a> `SM100_TMEM_STORE_16dp64b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5810 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5810-L5811)

<a id="binding-7374291067d545cf"></a> `SM100_TMEM_STORE_16dp64b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5857 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5857-L5858)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
