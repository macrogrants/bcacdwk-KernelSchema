# SM90 mma · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-b181a1052ac047b9"></a> `MMA_16x8x16_C64C64C64C64_TN`。A 输入的寄存器接口采用 `complex<double>[8]`；B 输入的寄存器接口采用 `complex<double>[4]`；C 累加输入的寄存器接口采用 `complex<double>[4]`；D 结果的寄存器接口采用 `complex<double>[4]`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90.hpp，272 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L272-L275)

<a id="binding-fc0e36553c628787"></a> `MMA_16x8x16_F64F64F64F64_TN`。A 输入的寄存器接口采用 8 个 `double`；B 输入的寄存器接口采用 4 个 `double`；C 累加输入的寄存器接口采用 4 个 `double`；D 结果的寄存器接口采用 4 个 `double`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90.hpp，120 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L120-L123)

<a id="binding-2366bc3dd4f98f5b"></a> `MMA_16x8x4_C64C64C64C64_TN`。A 输入的寄存器接口采用 `complex<double>[2]`；B 输入的寄存器接口采用 `complex<double>[1]`；C 累加输入的寄存器接口采用 `complex<double>[4]`；D 结果的寄存器接口采用 `complex<double>[4]`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90.hpp，155 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L155-L158)

<a id="binding-50b11abbef5cbdcd"></a> `MMA_16x8x4_F64F64F64F64_TN`。A 输入的寄存器接口采用 2 个 `double`；B 输入的寄存器接口采用 1 个 `double`；C 累加输入的寄存器接口采用 4 个 `double`；D 结果的寄存器接口采用 4 个 `double`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90.hpp，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L54-L57)

<a id="binding-250ffee23a09322a"></a> `MMA_16x8x8_C64C64C64C64_TN`。A 输入的寄存器接口采用 `complex<double>[4]`；B 输入的寄存器接口采用 `complex<double>[2]`；C 累加输入的寄存器接口采用 `complex<double>[4]`；D 结果的寄存器接口采用 `complex<double>[4]`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90.hpp，213 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L213-L216)

<a id="binding-6165b5ffc3fdf08d"></a> `MMA_16x8x8_F64F64F64F64_TN`。A 输入的寄存器接口采用 4 个 `double`；B 输入的寄存器接口采用 2 个 `double`；C 累加输入的寄存器接口采用 4 个 `double`；D 结果的寄存器接口采用 4 个 `double`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90.hpp，87 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L87-L90)

<a id="binding-0d2fcd6411f9269f"></a> `MMA_64x128x16_F16F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，699 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L699-L702)

<a id="binding-2e61902b91797158"></a> `MMA_64x128x16_F16F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，638 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L638-L641)

<a id="binding-059dbfce2df7df26"></a> `MMA_64x128x16_F32BF16BF16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2891 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2891-L2894)

<a id="binding-605411dac97978a4"></a> `MMA_64x128x16_F32BF16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2810 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2810-L2813)

<a id="binding-d812c1db19f95772"></a> `MMA_64x128x16_F32F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1715 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1715-L1718)

<a id="binding-73061cea23fe991e"></a> `MMA_64x128x16_F32F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1634 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1634-L1637)

<a id="binding-c12891f2a03b6dc5"></a> `MMA_64x128x32_F16E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14038 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14038-L14041)

<a id="binding-11b7ff75b659e8df"></a> `MMA_64x128x32_F16E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13979 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13979-L13982)

<a id="binding-22fc0b6d882c87cc"></a> `MMA_64x128x32_F16E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16034 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16034-L16037)

<a id="binding-5bbabea0ffe830f8"></a> `MMA_64x128x32_F16E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15975 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15975-L15978)

<a id="binding-7049682f6b3e5697"></a> `MMA_64x128x32_F16E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18030 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18030-L18033)

<a id="binding-a6afbd8870ee564f"></a> `MMA_64x128x32_F16E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17971 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17971-L17974)

<a id="binding-1b4d4b22e49e8fd4"></a> `MMA_64x128x32_F16E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20026 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20026-L20029)

<a id="binding-0ec958563f1545cf"></a> `MMA_64x128x32_F16E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19967 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19967-L19970)

<a id="binding-811708162ca2569a"></a> `MMA_64x128x32_F32E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14176 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14176-L14179)

<a id="binding-9ed4e14a87f8a366"></a> `MMA_64x128x32_F32E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，14097 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14097-L14100)

<a id="binding-fc81035a7fae74f6"></a> `MMA_64x128x32_F32E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16172 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16172-L16175)

<a id="binding-2976aef4e72cbadc"></a> `MMA_64x128x32_F32E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，16093 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16093-L16096)

<a id="binding-a6dad094dcadb07d"></a> `MMA_64x128x32_F32E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18168 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18168-L18171)

<a id="binding-ecb16763d4c2474a"></a> `MMA_64x128x32_F32E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，18089 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18089-L18092)

<a id="binding-c8d84707c8d37d15"></a> `MMA_64x128x32_F32E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20164 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20164-L20167)

<a id="binding-d67200806f693f86"></a> `MMA_64x128x32_F32E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，20085 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20085-L20088)

<a id="binding-0713f44419339a58"></a> `MMA_64x128x32_S32S8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6081 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6081-L6084)

<a id="binding-fe54972feb9b48cf"></a> `MMA_64x128x32_S32S8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6156 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6156-L6159)

<a id="binding-390f9408daaaaefb"></a> `MMA_64x128x32_S32S8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5025 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5025-L5028)

<a id="binding-c7aee58f6035d2be"></a> `MMA_64x128x32_S32S8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5100 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5100-L5103)

<a id="binding-002996f3da64e007"></a> `MMA_64x128x32_S32S8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8193 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8193-L8196)

<a id="binding-51da175956eba7e5"></a> `MMA_64x128x32_S32S8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8268 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8268-L8271)

<a id="binding-c0924ee5b151ff20"></a> `MMA_64x128x32_S32S8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7137 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7137-L7140)

<a id="binding-2d06105919495a19"></a> `MMA_64x128x32_S32S8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7212 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7212-L7215)

<a id="binding-9f157d4b33d28dd3"></a> `MMA_64x128x32_S32U8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10305 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10305-L10308)

<a id="binding-6b62caf5d30a2526"></a> `MMA_64x128x32_S32U8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10380 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10380-L10383)

<a id="binding-a975b21c4d6a4b4c"></a> `MMA_64x128x32_S32U8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9249 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9249-L9252)

<a id="binding-e6ef3798015b0cec"></a> `MMA_64x128x32_S32U8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9324 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9324-L9327)

<a id="binding-1f1b3439d0abdbf6"></a> `MMA_64x128x32_S32U8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12417 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12417-L12420)

<a id="binding-56530a787b58eb13"></a> `MMA_64x128x32_S32U8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12492 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12492-L12495)

<a id="binding-db94cb860049b85d"></a> `MMA_64x128x32_S32U8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11361 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11361-L11364)

<a id="binding-351da0f4d05c6cfa"></a> `MMA_64x128x32_S32U8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11436 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11436-L11439)

<a id="binding-54cf2bf00b48f2b6"></a> `MMA_64x128x8_F32TF32TF32_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4028 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4028-L4031)

<a id="binding-8f4f6e9a2b0e8eeb"></a> `MMA_64x128x8_F32TF32TF32_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 64 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3949 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3949-L3952)

<a id="binding-999b5394031ac358"></a> `MMA_64x16x16_F16F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，276 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L276-L279)

<a id="binding-2387071db2b112fe"></a> `MMA_64x16x16_F16F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，232 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L232-L235)

<a id="binding-f45c0f36a4828511"></a> `MMA_64x16x16_F32BF16BF16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2386 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2386-L2389)

<a id="binding-4a0390d7f86b1c24"></a> `MMA_64x16x16_F32BF16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2340 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2340-L2343)

<a id="binding-28b97c8e837a0599"></a> `MMA_64x16x16_F32F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1210 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1210-L1213)

<a id="binding-a594dc7204d320da"></a> `MMA_64x16x16_F32F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1164 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1164-L1167)

<a id="binding-2c4f990ade966d26"></a> `MMA_64x16x32_F16E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13201 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13201-L13204)

<a id="binding-0739bd6365a31736"></a> `MMA_64x16x32_F16E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13159 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13159-L13162)

<a id="binding-99adea3af8124d49"></a> `MMA_64x16x32_F16E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15197 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15197-L15200)

<a id="binding-ad94d7b59422c562"></a> `MMA_64x16x32_F16E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15155 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15155-L15158)

<a id="binding-f69a8ed95f4876b3"></a> `MMA_64x16x32_F16E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17193 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17193-L17196)

<a id="binding-b6aa881b88378231"></a> `MMA_64x16x32_F16E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17151 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17151-L17154)

<a id="binding-ecb8366f4ab03577"></a> `MMA_64x16x32_F16E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19189 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19189-L19192)

<a id="binding-604fbb8fae57aa62"></a> `MMA_64x16x32_F16E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19147-L19150)

<a id="binding-99bf255bd8d21756"></a> `MMA_64x16x32_F32E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13287 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13287-L13290)

<a id="binding-ced043899f228904"></a> `MMA_64x16x32_F32E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13243 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13243-L13246)

<a id="binding-847a0d93d78d8ce2"></a> `MMA_64x16x32_F32E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15283 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15283-L15286)

<a id="binding-dcec3011048869fb"></a> `MMA_64x16x32_F32E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15239 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15239-L15242)

<a id="binding-90d91811c76b4638"></a> `MMA_64x16x32_F32E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17279 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17279-L17282)

<a id="binding-e8faaf4fa014c73d"></a> `MMA_64x16x32_F32E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17235 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17235-L17238)

<a id="binding-a1ec64e1bbf7200e"></a> `MMA_64x16x32_F32E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19275 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19275-L19278)

<a id="binding-d20235ce77263e31"></a> `MMA_64x16x32_F32E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19231 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19231-L19234)

<a id="binding-30373278405bfe72"></a> `MMA_64x16x32_S32S8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5671 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5671-L5674)

<a id="binding-1afe9046e0594e1c"></a> `MMA_64x16x32_S32S8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5711 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5711-L5714)

<a id="binding-7543407ad8f42d0a"></a> `MMA_64x16x32_S32S8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4615 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4615-L4618)

<a id="binding-6bebdda3d4fbdae1"></a> `MMA_64x16x32_S32S8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4655 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4655-L4658)

<a id="binding-b11399c5857a143d"></a> `MMA_64x16x32_S32S8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7783 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7783-L7786)

<a id="binding-b07cb57604ba84d5"></a> `MMA_64x16x32_S32S8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7823 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7823-L7826)

<a id="binding-27a4c516d2709526"></a> `MMA_64x16x32_S32S8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6727 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6727-L6730)

[返回SM90 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
