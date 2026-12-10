# SM100 gemm · 操作数、布局与 tile 的绑定（5）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-1c01623e3e4f7aa6"></a> `SM100_TMEM_STORE_16dp64b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5531 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5531-L5532)

<a id="binding-6944f76627133185"></a> `SM100_TMEM_STORE_16dp64b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5578 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5578-L5579)

<a id="binding-d9cfa29941861e35"></a> `SM100_TMEM_STORE_16dp64b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5558 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L5558-L5559)

<a id="binding-c3d0d59b490694e4"></a> `SM100_TMEM_STORE_16dp64b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5605 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L5605-L5606)

<a id="binding-6b7d1d92c218b937"></a> `SM100_TMEM_STORE_32dp32b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7331 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7331-L7332)

<a id="binding-5d283ef3cc58c1da"></a> `SM100_TMEM_STORE_32dp32b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7378 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7378-L7379)

<a id="binding-c2ed10fd94ac6c0f"></a> `SM100_TMEM_STORE_32dp32b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7448 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7448-L7449)

<a id="binding-fd0b24b8f4f25407"></a> `SM100_TMEM_STORE_32dp32b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7495 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7495-L7496)

<a id="binding-aa3e689703fd9e83"></a> `SM100_TMEM_STORE_32dp32b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7037 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7037-L7038)

<a id="binding-bc2095d4089d1068"></a> `SM100_TMEM_STORE_32dp32b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7084 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7084-L7085)

<a id="binding-4ec966fb6d6ee0e3"></a> `SM100_TMEM_STORE_32dp32b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7070 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7070-L7071)

<a id="binding-70cc7461f05f3c1d"></a> `SM100_TMEM_STORE_32dp32b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7117 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7117-L7118)

<a id="binding-1ffd7b0be5777985"></a> `SM100_TMEM_STORE_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6839 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6839-L6840)

<a id="binding-d896dc16a1e071ef"></a> `SM100_TMEM_STORE_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6886 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6886-L6887)

<a id="binding-5cc748fd763bba47"></a> `SM100_TMEM_STORE_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6863 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6863-L6864)

<a id="binding-74f3c11a1438c3ff"></a> `SM100_TMEM_STORE_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6910 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6910-L6911)

<a id="binding-a3b299490dc3bd8d"></a> `SM100_TMEM_STORE_32dp32b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6887 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6887-L6888)

<a id="binding-f5694cae298114a9"></a> `SM100_TMEM_STORE_32dp32b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6934 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6934-L6935)

<a id="binding-6a55c43411c45a03"></a> `SM100_TMEM_STORE_32dp32b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6911 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6911-L6912)

<a id="binding-23fd552ab0c7b4d3"></a> `SM100_TMEM_STORE_32dp32b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6958 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6958-L6959)

<a id="binding-195091320347137d"></a> `SM100_TMEM_STORE_32dp32b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7103 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7103-L7104)

<a id="binding-b424f925616ae222"></a> `SM100_TMEM_STORE_32dp32b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7150 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7150-L7151)

<a id="binding-79b9eab8faf1d16b"></a> `SM100_TMEM_STORE_32dp32b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7148 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7148-L7149)

<a id="binding-7227d278cc20ac99"></a> `SM100_TMEM_STORE_32dp32b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7195 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7195-L7196)

<a id="binding-86ca6ad033caf0e7"></a> `SM100_TMEM_STORE_32dp32b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6935 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6935-L6936)

<a id="binding-746768274ab6a489"></a> `SM100_TMEM_STORE_32dp32b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6982 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L6982-L6983)

<a id="binding-0982e834ef661420"></a> `SM100_TMEM_STORE_32dp32b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6959 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6959-L6960)

<a id="binding-c0e1d35be753242a"></a> `SM100_TMEM_STORE_32dp32b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7006 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7006-L7007)

<a id="binding-890a95748b0ec7fe"></a> `SM100_TMEM_STORE_32dp32b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7193 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7193-L7194)

<a id="binding-e5c6d107abb7ff8a"></a> `SM100_TMEM_STORE_32dp32b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7240 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7240-L7241)

<a id="binding-068d28b2334273ac"></a> `SM100_TMEM_STORE_32dp32b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7262 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7262-L7263)

<a id="binding-e5b4da40dbee4570"></a> `SM100_TMEM_STORE_32dp32b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7309 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7309-L7310)

<a id="binding-5315a9ff1835f296"></a> `SM100_TMEM_STORE_32dp32b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6983 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L6983-L6984)

<a id="binding-d9844afc84ddbd11"></a> `SM100_TMEM_STORE_32dp32b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7030 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7030-L7031)

<a id="binding-d2f64926a96f1d82"></a> `SM100_TMEM_STORE_32dp32b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7010 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L7010-L7011)

<a id="binding-280302e599ff74b1"></a> `SM100_TMEM_STORE_32dp32b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7057 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L7057-L7058)

<a id="binding-dec63530b3b2b9bd"></a> `SM100_U8x16_LDSM_T`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，87 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L87-L88)

<a id="binding-c62b80f0cf83e513"></a> `SM100_U8x16_LDSM_T`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，128 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L128-L129)

<a id="binding-0e7b5271b1ed3dfa"></a> `SM100_U8x16_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，301 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L301-L302)

<a id="binding-62559ba4b09c8ea3"></a> `SM100_U8x16_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，342 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L342-L343)

<a id="binding-12d8ed714ba88be3"></a> `SM100_U8x4_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，257 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L257-L258)

<a id="binding-870f9afba1ede83d"></a> `SM100_U8x4_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，298 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L298-L299)

<a id="binding-3299331353ea4742"></a> `SM100_U8x8_LDSM_T`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，56 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L56-L57)

<a id="binding-aaef63602363b02f"></a> `SM100_U8x8_LDSM_T`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，97 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L97-L98)

<a id="binding-f42241e6b71dc8e2"></a> `SM100_U8x8_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，279 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L279-L280)

<a id="binding-146cc5e1db533deb"></a> `SM100_U8x8_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，320 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L320-L321)

<a id="binding-6f30ac859c789a5e"></a> `SM100_UTCCP_128dp128bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，370 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L370-L371)

<a id="binding-1c0f7a82fcd8b2a9"></a> `SM100_UTCCP_128dp128bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，408 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L408-L409)

<a id="binding-2c75ba949e1d7727"></a> `SM100_UTCCP_128dp128bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，388 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L388-L389)

<a id="binding-e1241e2d3ef02717"></a> `SM100_UTCCP_128dp128bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，426 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L426-L427)

<a id="binding-62247ebf59bca942"></a> `SM100_UTCCP_128dp256bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，333 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L333-L334)

<a id="binding-ebd4bb99ec040622"></a> `SM100_UTCCP_128dp256bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，371 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L371-L372)

<a id="binding-f70c0b1b6e3f9348"></a> `SM100_UTCCP_128dp256bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，352 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L352-L353)

<a id="binding-3b16c9a5e706cc98"></a> `SM100_UTCCP_128dp256bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，390 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L390-L391)

<a id="binding-18d90dbb920e8bd5"></a> `SM100_UTCCP_2x64dp128bitlw0123_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，524 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L524-L525)

<a id="binding-6147730cf523d92b"></a> `SM100_UTCCP_2x64dp128bitlw0123_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，562 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L562-L563)

<a id="binding-3955d6307d6d0bf8"></a> `SM100_UTCCP_2x64dp128bitlw0123_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，545 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L545-L546)

<a id="binding-fbce836b393a1d40"></a> `SM100_UTCCP_2x64dp128bitlw0123_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，583 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L583-L584)

<a id="binding-7fc6d047894d9d71"></a> `SM100_UTCCP_2x64dp128bitlw0213_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，484 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L484-L485)

<a id="binding-dd659bb58168bfc0"></a> `SM100_UTCCP_2x64dp128bitlw0213_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，522 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L522-L523)

<a id="binding-82ab26a0551d1c33"></a> `SM100_UTCCP_2x64dp128bitlw0213_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，503 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L503-L504)

<a id="binding-1febf92d45b56330"></a> `SM100_UTCCP_2x64dp128bitlw0213_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，541 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L541-L542)

<a id="binding-af1da34ff249c8e4"></a> `SM100_UTCCP_4dp256bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，408 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L408-L409)

<a id="binding-c6608374caad0b50"></a> `SM100_UTCCP_4dp256bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，446 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L446-L447)

<a id="binding-315c0ff5777a1ff9"></a> `SM100_UTCCP_4dp256bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，427 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L427-L428)

<a id="binding-505afe7ab3c1ce1a"></a> `SM100_UTCCP_4dp256bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，465 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L465-L466)

<a id="binding-a4eb3d9b81e35fc6"></a> `SM100_UTCCP_4x32dp128bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，446 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L446-L447)

<a id="binding-4bc65478d626824e"></a> `SM100_UTCCP_4x32dp128bit_1cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，484 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L484-L485)

<a id="binding-b296ea13631afb39"></a> `SM100_UTCCP_4x32dp128bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，465 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100.hpp#L465-L466)

<a id="binding-2fdd32f3b91b7f40"></a> `SM100_UTCCP_4x32dp128bit_2cta`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint64_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，503 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100.hpp#L503-L504)

<a id="binding-33c357d363eb69e6"></a> `SM100_1x2x1_F32F32F32F32`。A 输入的寄存器接口采用 1 个 `float`；B 输入的寄存器接口采用 1 个 `float2`；C 累加输入的寄存器接口采用 1 个 `float2`；D 结果的寄存器接口采用 1 个 `float2`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100.hpp，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100.hpp#L64-L67)

<a id="binding-951534aaa8c5513f"></a> `SM100_2x1x1_F32F32F32F32`。A 输入的寄存器接口采用 1 个 `float2`；B 输入的寄存器接口采用 1 个 `float`；C 累加输入的寄存器接口采用 1 个 `float2`；D 结果的寄存器接口采用 1 个 `float2`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100.hpp，44 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100.hpp#L44-L47)

<a id="binding-0f6f564769c3825d"></a> `SM100_MMA_F16BF16_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，354 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L354-L357)

<a id="binding-b16a548ad0f3b7e1"></a> `SM100_MMA_F16BF16_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，427 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L427-L430)

<a id="binding-3deb45019ae9126b"></a> `SM100_MMA_F16BF16_2x1SM_SS_SCALED`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，478 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L478-L481)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
