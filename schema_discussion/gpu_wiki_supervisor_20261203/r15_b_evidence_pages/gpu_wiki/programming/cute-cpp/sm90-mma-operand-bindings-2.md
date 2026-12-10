# SM90 mma · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-b00bb767047cc62d"></a> `MMA_64x16x32_S32S8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6767 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6767-L6770)

<a id="binding-d0ca8c4a5c06adda"></a> `MMA_64x16x32_S32U8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9895 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9895-L9898)

<a id="binding-9e0c7c9a461cfdc7"></a> `MMA_64x16x32_S32U8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9935 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9935-L9938)

<a id="binding-1dd14d6299aa7519"></a> `MMA_64x16x32_S32U8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8839 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8839-L8842)

<a id="binding-838855bfd7db37a2"></a> `MMA_64x16x32_S32U8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8879 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8879-L8882)

<a id="binding-3ea5a0584399c40a"></a> `MMA_64x16x32_S32U8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12007 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12007-L12010)

<a id="binding-7949afbbef49f88d"></a> `MMA_64x16x32_S32U8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12047 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12047-L12050)

<a id="binding-89eae886da4a5c25"></a> `MMA_64x16x32_S32U8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10951 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10951-L10954)

<a id="binding-38993d04f336b492"></a> `MMA_64x16x32_S32U8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10991 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10991-L10994)

<a id="binding-37168528464b1d0d"></a> `MMA_64x16x8_F32TF32TF32_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3551 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3551-L3554)

<a id="binding-5ad80314cc397fca"></a> `MMA_64x16x8_F32TF32TF32_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3507 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3507-L3510)

<a id="binding-c5289679b4fa7cb5"></a> `MMA_64x192x16_F16F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，834 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L834-L837)

<a id="binding-ddad90fb1f2be6ab"></a> `MMA_64x192x16_F16F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，763 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L763-L766)

<a id="binding-8c6290bad7d874a4"></a> `MMA_64x192x16_F32BF16BF16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3076 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3076-L3079)

<a id="binding-0ad24a162af7cbd3"></a> `MMA_64x192x16_F32BF16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2975 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2975-L2978)

<a id="binding-2e4d0a9955dfdafb"></a> `MMA_64x192x16_F32F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1900 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1900-L1903)

<a id="binding-babb8dae58f91ec3"></a> `MMA_64x192x16_F32F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1799 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1799-L1802)

<a id="binding-924df696b0fea971"></a> `MMA_64x192x32_F16E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14324 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14324-L14327)

<a id="binding-e93a4387675dc63d"></a> `MMA_64x192x32_F16E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14255 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14255-L14258)

<a id="binding-6e890f0c3f7827d4"></a> `MMA_64x192x32_F16E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16320 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16320-L16323)

<a id="binding-29e2528476b3a89b"></a> `MMA_64x192x32_F16E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16251 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16251-L16254)

<a id="binding-95554a00b47f7b38"></a> `MMA_64x192x32_F16E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18316 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18316-L18319)

<a id="binding-2f5d13dfec50e863"></a> `MMA_64x192x32_F16E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18247 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18247-L18250)

<a id="binding-4272d222f55f2ffa"></a> `MMA_64x192x32_F16E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20312 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20312-L20315)

<a id="binding-6c89e92226904fee"></a> `MMA_64x192x32_F16E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 48 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20243 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20243-L20246)

<a id="binding-593e0187c45f30a7"></a> `MMA_64x192x32_F32E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14492 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14492-L14495)

<a id="binding-5e1cc09794628a04"></a> `MMA_64x192x32_F32E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14393 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14393-L14396)

<a id="binding-973b03d1ac92b977"></a> `MMA_64x192x32_F32E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16488 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16488-L16491)

<a id="binding-18e11ab59dfa0c3b"></a> `MMA_64x192x32_F32E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16389 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16389-L16392)

<a id="binding-32bc0316c3edd32a"></a> `MMA_64x192x32_F32E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18484 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18484-L18487)

<a id="binding-f7d06abec53d9088"></a> `MMA_64x192x32_F32E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18385 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18385-L18388)

<a id="binding-0e9208fb580f88b6"></a> `MMA_64x192x32_F32E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20480 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20480-L20483)

<a id="binding-037750f68dc60d46"></a> `MMA_64x192x32_F32E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20381 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20381-L20384)

<a id="binding-f008cfa58d7b04ab"></a> `MMA_64x192x32_S32S8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6231 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6231-L6234)

<a id="binding-b280a887cf6f353f"></a> `MMA_64x192x32_S32S8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6326 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6326-L6329)

<a id="binding-49301163d7d4d57c"></a> `MMA_64x192x32_S32S8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5175 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5175-L5178)

<a id="binding-82112e4309b96f1a"></a> `MMA_64x192x32_S32S8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5270 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5270-L5273)

<a id="binding-52f888b2b3e3acee"></a> `MMA_64x192x32_S32S8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8343 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8343-L8346)

<a id="binding-dfa28121790c581c"></a> `MMA_64x192x32_S32S8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8438 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8438-L8441)

<a id="binding-30e9ba67e91a9158"></a> `MMA_64x192x32_S32S8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7287 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7287-L7290)

<a id="binding-893a1b593bb75d13"></a> `MMA_64x192x32_S32S8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7382 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7382-L7385)

<a id="binding-c7d170ef4bdc90be"></a> `MMA_64x192x32_S32U8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10455 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10455-L10458)

<a id="binding-5fa9683fa2a9924b"></a> `MMA_64x192x32_S32U8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10550 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10550-L10553)

<a id="binding-c7b17865ea98bc57"></a> `MMA_64x192x32_S32U8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9399 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9399-L9402)

<a id="binding-37f7320c48e9af77"></a> `MMA_64x192x32_S32U8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9494 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9494-L9497)

<a id="binding-5e21cd821f0cb26a"></a> `MMA_64x192x32_S32U8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12567 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12567-L12570)

<a id="binding-dd027bf2d5bf57b1"></a> `MMA_64x192x32_S32U8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12662 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12662-L12665)

<a id="binding-fa4e1d0a328c93a2"></a> `MMA_64x192x32_S32U8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11511 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11511-L11514)

<a id="binding-f29f35179c235eef"></a> `MMA_64x192x32_S32U8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11606 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11606-L11609)

<a id="binding-bcc642e22a067f77"></a> `MMA_64x192x8_F32TF32TF32_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4206 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4206-L4209)

<a id="binding-1c3414f214849012"></a> `MMA_64x192x8_F32TF32TF32_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 96 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4107-L4110)

<a id="binding-e928a1ba075d59a6"></a> `MMA_64x256x16_F16F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，989 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L989-L992)

<a id="binding-082d6c75acc9f5b5"></a> `MMA_64x256x16_F16F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，908 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L908-L911)

<a id="binding-87eb6fb95456cc72"></a> `MMA_64x256x16_F32BF16BF16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3301 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3301-L3304)

<a id="binding-3390453783925ed3"></a> `MMA_64x256x16_F32BF16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3180 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3180-L3183)

<a id="binding-434960572988eeb4"></a> `MMA_64x256x16_F32F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2125 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2125-L2128)

<a id="binding-714f50197c748a41"></a> `MMA_64x256x16_F32F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2004 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2004-L2007)

<a id="binding-edee7aad80117140"></a> `MMA_64x256x32_F16E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14670 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14670-L14673)

<a id="binding-88d06aa03572c055"></a> `MMA_64x256x32_F16E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14591 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14591-L14594)

<a id="binding-b75bb0a4aebc5ba1"></a> `MMA_64x256x32_F16E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16666 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16666-L16669)

<a id="binding-2e8d51e3ecd78f6f"></a> `MMA_64x256x32_F16E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16587 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16587-L16590)

<a id="binding-bbccd29ef41b371f"></a> `MMA_64x256x32_F16E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18662 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18662-L18665)

<a id="binding-a7a15efb8f34243b"></a> `MMA_64x256x32_F16E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18583 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18583-L18586)

<a id="binding-71053b58ae2d71c3"></a> `MMA_64x256x32_F16E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20658 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20658-L20661)

<a id="binding-1cc0e42a5558b8ea"></a> `MMA_64x256x32_F16E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20579 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20579-L20582)

<a id="binding-bd90bf8f64a54848"></a> `MMA_64x256x32_F32E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14868 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14868-L14871)

<a id="binding-6f513e8174cd12ef"></a> `MMA_64x256x32_F32E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14749 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14749-L14752)

<a id="binding-4a30ff294ef1dd14"></a> `MMA_64x256x32_F32E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16864 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16864-L16867)

<a id="binding-4d2aedaa655fcd95"></a> `MMA_64x256x32_F32E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16745 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16745-L16748)

<a id="binding-8007ee7bbb15a841"></a> `MMA_64x256x32_F32E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18860 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18860-L18863)

<a id="binding-2a9576af53ef8866"></a> `MMA_64x256x32_F32E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18741 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18741-L18744)

<a id="binding-04ce5e4f7922e22c"></a> `MMA_64x256x32_F32E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20856 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20856-L20859)

<a id="binding-184717d1450411f0"></a> `MMA_64x256x32_F32E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20737 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20737-L20740)

<a id="binding-33cb4d2d5b47c480"></a> `MMA_64x256x32_S32S8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6421 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6421-L6424)

<a id="binding-49f98a02bf5a1e35"></a> `MMA_64x256x32_S32S8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6536 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6536-L6539)

[返回SM90 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
