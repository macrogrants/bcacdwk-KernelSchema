# SM90 mma · 操作数、布局与 tile 的绑定（3）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-b28770d56d5285ef"></a> `MMA_64x256x32_S32S8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5365 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5365-L5368)

<a id="binding-3c2aa751fc699340"></a> `MMA_64x256x32_S32S8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5480 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5480-L5483)

<a id="binding-c06f507441f07aea"></a> `MMA_64x256x32_S32S8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8533 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8533-L8536)

<a id="binding-21c20f618c7bcb2c"></a> `MMA_64x256x32_S32S8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8648 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8648-L8651)

<a id="binding-4c29c33412ab4f7a"></a> `MMA_64x256x32_S32S8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7477 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7477-L7480)

<a id="binding-1bc2cb7c81f70adc"></a> `MMA_64x256x32_S32S8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7592 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7592-L7595)

<a id="binding-4d16c6e559dea633"></a> `MMA_64x256x32_S32U8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10645 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10645-L10648)

<a id="binding-9fce5fd63d76157c"></a> `MMA_64x256x32_S32U8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10760 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10760-L10763)

<a id="binding-f09ef1ce46d99b78"></a> `MMA_64x256x32_S32U8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9589 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9589-L9592)

<a id="binding-f7ca35e609fbb178"></a> `MMA_64x256x32_S32U8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9704 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9704-L9707)

<a id="binding-8a39829520059370"></a> `MMA_64x256x32_S32U8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12757 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12757-L12760)

<a id="binding-a82db2b3b403c9d2"></a> `MMA_64x256x32_S32U8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12872 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12872-L12875)

<a id="binding-53e93047642fe0ff"></a> `MMA_64x256x32_S32U8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11701 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11701-L11704)

<a id="binding-bab9ed10b6ec5a41"></a> `MMA_64x256x32_S32U8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11816 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11816-L11819)

<a id="binding-083dd796496f861c"></a> `MMA_64x256x8_F32TF32TF32_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4424 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4424-L4427)

<a id="binding-18ccb16cf0f34500"></a> `MMA_64x256x8_F32TF32TF32_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 128 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4305 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4305-L4308)

<a id="binding-bab26d2333366511"></a> `MMA_64x32x16_F16F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，369 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L369-L372)

<a id="binding-8b4bcf5c96269373"></a> `MMA_64x32x16_F16F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，323 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L323-L326)

<a id="binding-4e0652b03083e31c"></a> `MMA_64x32x16_F32BF16BF16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2486 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2486-L2489)

<a id="binding-ad97ab82ddcbe640"></a> `MMA_64x32x16_F32BF16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2435 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2435-L2438)

<a id="binding-76878ef186c69f07"></a> `MMA_64x32x16_F32F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1310 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1310-L1313)

<a id="binding-07fd45b82ae58869"></a> `MMA_64x32x16_F32F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1259 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1259-L1262)

<a id="binding-fc71459769520b61"></a> `MMA_64x32x32_F16E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13375 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13375-L13378)

<a id="binding-84099316ba2fe227"></a> `MMA_64x32x32_F16E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13331 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13331-L13334)

<a id="binding-abb79acc96b0b236"></a> `MMA_64x32x32_F16E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15371 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15371-L15374)

<a id="binding-db9f4bda9fad531f"></a> `MMA_64x32x32_F16E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15327 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15327-L15330)

<a id="binding-b6615c2d218b31d7"></a> `MMA_64x32x32_F16E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17367 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17367-L17370)

<a id="binding-c11ac1afb378a95d"></a> `MMA_64x32x32_F16E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17323 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17323-L17326)

<a id="binding-9a51adf407e20296"></a> `MMA_64x32x32_F16E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19363 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19363-L19366)

<a id="binding-ba3bb0aa43f831be"></a> `MMA_64x32x32_F16E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 8 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19319 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19319-L19322)

<a id="binding-1938a6dec4499931"></a> `MMA_64x32x32_F32E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13468 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13468-L13471)

<a id="binding-466aa4bc21803274"></a> `MMA_64x32x32_F32E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13419 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13419-L13422)

<a id="binding-e7aa5a57f4fee183"></a> `MMA_64x32x32_F32E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15464 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15464-L15467)

<a id="binding-9876b2d880759e9c"></a> `MMA_64x32x32_F32E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15415 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15415-L15418)

<a id="binding-78bdc7f2acdd72bb"></a> `MMA_64x32x32_F32E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17460 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17460-L17463)

<a id="binding-1f51a8747d76ea22"></a> `MMA_64x32x32_F32E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17411 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17411-L17414)

<a id="binding-5ec4ddac841e41d2"></a> `MMA_64x32x32_F32E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19456 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19456-L19459)

<a id="binding-c1db318323076b39"></a> `MMA_64x32x32_F32E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19407 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19407-L19410)

<a id="binding-5d953a0dedfe9bf5"></a> `MMA_64x32x32_S32S8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5751 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5751-L5754)

<a id="binding-ea5b894371cbed42"></a> `MMA_64x32x32_S32S8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，5796 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5796-L5799)

<a id="binding-166ffdce5d3c108a"></a> `MMA_64x32x32_S32S8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4695 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4695-L4698)

<a id="binding-9e8e9c6a21ab2ad3"></a> `MMA_64x32x32_S32S8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，4740 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4740-L4743)

<a id="binding-0cb027d20964df97"></a> `MMA_64x32x32_S32S8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7863 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7863-L7866)

<a id="binding-c63aa219a1afb14c"></a> `MMA_64x32x32_S32S8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，7908 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7908-L7911)

<a id="binding-bad59d7a0cd3d968"></a> `MMA_64x32x32_S32S8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6807 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6807-L6810)

<a id="binding-c6551b13dca3b886"></a> `MMA_64x32x32_S32S8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，6852 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6852-L6855)

<a id="binding-25a3f894625e210a"></a> `MMA_64x32x32_S32U8S8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，9975 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9975-L9978)

<a id="binding-d291e9aa2fdd809a"></a> `MMA_64x32x32_S32U8S8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，10020 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L10020-L10023)

<a id="binding-4b82001609e96109"></a> `MMA_64x32x32_S32U8S8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8919 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8919-L8922)

<a id="binding-1dcab7c12cfa7c13"></a> `MMA_64x32x32_S32U8S8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，8964 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L8964-L8967)

<a id="binding-aa71d9d6161e4bad"></a> `MMA_64x32x32_S32U8U8_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12087 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12087-L12090)

<a id="binding-0968e89d067555a6"></a> `MMA_64x32x32_S32U8U8_RS_TN_SATURATE`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，12132 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L12132-L12135)

<a id="binding-faa8cbcc07dbf847"></a> `MMA_64x32x32_S32U8U8_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11031 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11031-L11034)

<a id="binding-c7efaa3f3bf95c0a"></a> `MMA_64x32x32_S32U8U8_SS_TN_SATURATE`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，11076 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11076-L11079)

<a id="binding-81cb4a87ef4eb804"></a> `MMA_64x32x8_F32TF32TF32_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3644 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3644-L3647)

<a id="binding-52c4263f50cc2202"></a> `MMA_64x32x8_F32TF32TF32_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，3595 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3595-L3598)

<a id="binding-5c15cd3c9def0231"></a> `MMA_64x64x16_F16F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，469 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L469-L472)

<a id="binding-a96217e5af692a30"></a> `MMA_64x64x16_F16F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，418 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L418-L421)

<a id="binding-73df559f176ee5e4"></a> `MMA_64x64x16_F32BF16BF16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2601 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2601-L2604)

<a id="binding-784d130999162ce6"></a> `MMA_64x64x16_F32BF16BF16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，2540 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2540-L2543)

<a id="binding-5a0a4d70ec7062c8"></a> `MMA_64x64x16_F32F16F16_RS`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1425 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1425-L1428)

<a id="binding-3274ab443cedb75b"></a> `MMA_64x64x16_F32F16F16_SS`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，1364 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1364-L1367)

<a id="binding-8b69e79876e7fa7d"></a> `MMA_64x64x32_F16E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13566 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13566-L13569)

<a id="binding-6bffa471abdcbda9"></a> `MMA_64x64x32_F16E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13517 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13517-L13520)

<a id="binding-b67df605f7d9e1fd"></a> `MMA_64x64x32_F16E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15562 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15562-L15565)

<a id="binding-808dbbba5c2579f0"></a> `MMA_64x64x32_F16E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15513 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15513-L15516)

<a id="binding-5c3a623da75dc7dc"></a> `MMA_64x64x32_F16E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17558 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17558-L17561)

<a id="binding-09dc4f553c756309"></a> `MMA_64x64x32_F16E5M2E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17509 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17509-L17512)

<a id="binding-941baea902ac5f33"></a> `MMA_64x64x32_F16E5M2E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19554 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19554-L19557)

<a id="binding-aaf1299fd87b733a"></a> `MMA_64x64x32_F16E5M2E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 16 个 `uint32_t`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，19505 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19505-L19508)

<a id="binding-3492e1a9f68a5dd2"></a> `MMA_64x64x32_F32E4M3E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13674 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13674-L13677)

<a id="binding-10191d9c2258cbf5"></a> `MMA_64x64x32_F32E4M3E4M3_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，13615 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13615-L13618)

<a id="binding-5e6a1abb238860b9"></a> `MMA_64x64x32_F32E4M3E5M2_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15670 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15670-L15673)

<a id="binding-743e05dc4e55a8c4"></a> `MMA_64x64x32_F32E4M3E5M2_SS_TN`。A 输入的寄存器接口采用 1 个 `uint64_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，15611 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15611-L15614)

<a id="binding-064798255df7822c"></a> `MMA_64x64x32_F32E5M2E4M3_RS_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint64_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 void（此别名无该类型的值）。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm90_gmma.hpp，17666 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17666-L17669)

[返回SM90 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
