# SM100 gemm · 操作数、布局与 tile 的绑定（6）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-e3afb1207a22d084"></a> `SM100_MMA_F16BF16_2x1SM_SS_SCALED`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，551 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L551-L554)

<a id="binding-261caf5d00fb49b6"></a> `SM100_MMA_F16BF16_2x1SM_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，676 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L676-L679)

<a id="binding-69afcfcfa16ba0b6"></a> `SM100_MMA_F16BF16_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，438 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L438-L441)

<a id="binding-b305bc95a805e681"></a> `SM100_MMA_F16BF16_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，511 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L511-L514)

<a id="binding-6accc02b4a5b18f0"></a> `SM100_MMA_F16BF16_2x1SM_TS_SCALED`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，521 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L521-L524)

<a id="binding-8f531593bf0c0bb6"></a> `SM100_MMA_F16BF16_2x1SM_TS_SCALED`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，594 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L594-L597)

<a id="binding-6eb5ee903503f749"></a> `SM100_MMA_F16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，99 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L99-L102)

<a id="binding-e939f3380960c7b6"></a> `SM100_MMA_F16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，92 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L92-L95)

<a id="binding-a8e39d0483081c04"></a> `SM100_MMA_F16BF16_SS_SCALED`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，229 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L229-L232)

<a id="binding-60ea269f11035314"></a> `SM100_MMA_F16BF16_SS_SCALED`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，220 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L220-L223)

<a id="binding-da63b20cc38ed17e"></a> `SM100_MMA_F16BF16_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，347 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L347-L350)

<a id="binding-a2a022856ebdaf92"></a> `SM100_MMA_F16BF16_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，187 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L187-L190)

<a id="binding-877f5f5ec966d20b"></a> `SM100_MMA_F16BF16_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，180 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L180-L183)

<a id="binding-75566f119e60b0f4"></a> `SM100_MMA_F16BF16_TS_SCALED`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，274 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L274-L277)

<a id="binding-fd341dfafaef24b0"></a> `SM100_MMA_F16BF16_TS_SCALED`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，265 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L265-L268)

<a id="binding-cad322a61cc01fde"></a> `SM100_MMA_F8F6F4_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，881 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L881-L884)

<a id="binding-b68e593719a2d586"></a> `SM100_MMA_F8F6F4_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1201 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1201-L1204)

<a id="binding-943b22bfe4131ce8"></a> `SM100_MMA_F8F6F4_2x1SM_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1322 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1322-L1325)

<a id="binding-7cd431df569e0756"></a> `SM100_MMA_F8F6F4_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，847 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L847-L850)

<a id="binding-9cd5eeb2432ae277"></a> `SM100_MMA_F8F6F4_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1082 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1082-L1085)

<a id="binding-7fb062c651a95232"></a> `SM100_MMA_F8F6F4_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，721 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L721-L724)

<a id="binding-b21901f6eb484c36"></a> `SM100_MMA_F8F6F4_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，956 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L956-L959)

<a id="binding-4c4fd4f91c7a19b9"></a> `SM100_MMA_F8F6F4_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1125 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1125-L1128)

<a id="binding-f5f595b82b5ebf29"></a> `SM100_MMA_F8F6F4_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，806 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L806-L809)

<a id="binding-9e57d3a70b36ed3c"></a> `SM100_MMA_F8F6F4_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1041 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1041-L1044)

<a id="binding-23d5b29ddcd47ceb"></a> `SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1575 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1575-L1578)

<a id="binding-3bbca2dc106a328e"></a> `SM100_MMA_MXF4NVF4_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1434 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1434-L1437)

<a id="binding-689fff606d1067a0"></a> `SM100_MMA_MXF4_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1028 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L1028-L1031)

<a id="binding-f92e217154de67bb"></a> `SM100_MMA_MXF4_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1506 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1506-L1509)

<a id="binding-b78ef1d50dfe2b66"></a> `SM100_MMA_MXF4_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，963 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L963-L966)

<a id="binding-53b28688362705f6"></a> `SM100_MMA_MXF4_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1364 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1364-L1367)

<a id="binding-6267c508e9d1a1bd"></a> `SM100_MMA_MXF8F6F4_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，921 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L921-L924)

<a id="binding-f914c624001e6159"></a> `SM100_MMA_MXF8F6F4_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1282 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1282-L1285)

<a id="binding-f3f9130ab73739e9"></a> `SM100_MMA_MXF8F6F4_2x1SM_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1241 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1241-L1244)

<a id="binding-c1976c4c36084119"></a> `SM100_MMA_MXF8F6F4_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，760 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L760-L763)

<a id="binding-516adda4f5776e9c"></a> `SM100_MMA_MXF8F6F4_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，995 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L995-L998)

<a id="binding-b42d81049133d1f1"></a> `SM100_MMA_MXF8F6F4_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1165 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1165-L1168)

<a id="binding-cd37fcf3b42fb307"></a> `SM100_MMA_S8_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，643 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L643-L646)

<a id="binding-43badcbf09fdced5"></a> `SM100_MMA_S8_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，839 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L839-L842)

<a id="binding-9a8a76b516fe3769"></a> `SM100_MMA_S8_2x1SM_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，921 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L921-L924)

<a id="binding-6c66b5899c4db509"></a> `SM100_MMA_S8_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，685 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L685-L688)

<a id="binding-c73a4b36d8c1a688"></a> `SM100_MMA_S8_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，881 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L881-L884)

<a id="binding-6b57cef9bfff23ec"></a> `SM100_MMA_S8_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，563 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L563-L566)

<a id="binding-3400ecaa690551b7"></a> `SM100_MMA_S8_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，718 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L718-L721)

<a id="binding-92a49788c8850abd"></a> `SM100_MMA_S8_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，799 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L799-L802)

<a id="binding-27aef947d5735aa1"></a> `SM100_MMA_S8_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，604 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L604-L607)

<a id="binding-1c483ca8d4d8d2dc"></a> `SM100_MMA_S8_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，759 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L759-L762)

<a id="binding-29a617abd7e49b93"></a> `SM100_MMA_TF32_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，314 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L314-L317)

<a id="binding-0d494d5f7bb9f307"></a> `SM100_MMA_TF32_2x1SM_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，387 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L387-L390)

<a id="binding-7725a040293a3c90"></a> `SM100_MMA_TF32_2x1SM_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，635 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L635-L638)

<a id="binding-a876a51db5824d31"></a> `SM100_MMA_TF32_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，396 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L396-L399)

<a id="binding-7b2d0193bfbe8344"></a> `SM100_MMA_TF32_2x1SM_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，469 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L469-L472)

<a id="binding-7a1719f158bef5fd"></a> `SM100_MMA_TF32_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，57 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L57-L60)

<a id="binding-ad0f52e21fe73c67"></a> `SM100_MMA_TF32_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，52 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L52-L55)

<a id="binding-35a058e83e217a53"></a> `SM100_MMA_TF32_SS_SPARSE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，306 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L306-L309)

<a id="binding-eca3c4f995f3147d"></a> `SM100_MMA_TF32_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，143 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L143-L146)

<a id="binding-6d7c279685aa53ef"></a> `SM100_MMA_TF32_TS`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，136 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L136-L139)

<a id="binding-d1455e60e2db977f"></a> `SM103_MXF4_ULTRA_2x1SM_SS_VS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1718 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1718-L1721)

<a id="binding-0b091263d9609b4a"></a> `SM103_MXF4_ULTRA_SS_VS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 1 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm100_umma.hpp，1649 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1649-L1652)

<a id="binding-9c9bae5aa7a30da9"></a> `Copy_Traits<SM100_LOAD_256bit_CACHE_NOALLOCATION>`。目标视图采用 `Layout<Shape<_1,_256>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_256>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，53 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L53-L58)

<a id="binding-c124cb94237d3ec7"></a> `Copy_Traits<SM100_STORE_256bit_CACHE_NOALLOCATION>`。目标视图采用 `Layout<Shape<_1,_256>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_256>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L68-L73)

<a id="binding-8286debc098b4f5b"></a> `Copy_Traits<SM100_SU4_DU8x16_x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，117 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L117-L124)

<a id="binding-dac9488f097c2fe6"></a> `Copy_Traits<SM100_SU4_DU8x16_x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，89 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L89-L96)

<a id="binding-8aecd7c9538ba7a7"></a> `Copy_Traits<SM100_SU4_DU8x16_x2_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _2>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，151 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L151-L158)

<a id="binding-e271b104b9542052"></a> `Copy_Traits<SM100_SU4_DU8x16_x2_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _2>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，123 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L123-L130)

<a id="binding-e1656a82f67ee5bd"></a> `Copy_Traits<SM100_SU4_DU8x16_x4_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _4>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，185 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L185-L191)

<a id="binding-98bc93b99d34dbe6"></a> `Copy_Traits<SM100_SU4_DU8x16_x4_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _4>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，157 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L157-L163)

<a id="binding-9197cc5631687f49"></a> `Copy_Traits<SM100_SU6_DU8x16_x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，134 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L134-L141)

<a id="binding-a71c7a04d7342a1f"></a> `Copy_Traits<SM100_SU6_DU8x16_x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，106 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L106-L113)

<a id="binding-df8d93679c5bfacd"></a> `Copy_Traits<SM100_SU6_DU8x16_x2_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _2>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，168 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L168-L175)

<a id="binding-bc0868172955a402"></a> `Copy_Traits<SM100_SU6_DU8x16_x2_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _2>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，140 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L140-L147)

<a id="binding-678e9b629ec74837"></a> `Copy_Traits<SM100_SU6_DU8x16_x4_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _4>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，201 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L201-L207)

<a id="binding-6f40e6a55da4389d"></a> `Copy_Traits<SM100_SU6_DU8x16_x4_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _4>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，173 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L173-L179)

<a id="binding-ff55963b4e9cd64f"></a> `Copy_Traits<SM100_TMEM_LOAD_16dp128b16x>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_32, _2, _16>>, Stride<Stride<_32,_2048>,Stride< _1,_16384,_128>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape <_32,_32768>, Stride< _0, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，817 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100.hpp#L817-L821)

<a id="binding-61b4c1ad129f11e3"></a> `Copy_Traits<SM100_TMEM_LOAD_16dp128b16x>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_32, _2, _16>>, Stride<Stride<_32,_2048>,Stride< _1,_16384,_128>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape <_32,_32768>, Stride< _0, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm100.hpp，1508 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100.hpp#L1508-L1512)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
