# SM89 mma · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-8b09ae3fd26b8226"></a> `SM89_16x8x32_F16E4M3E4M3F16_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，182 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L182-L185)

<a id="binding-40c6e72a776187fe"></a> `SM89_16x8x32_F16E4M3E5M2F16_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，211 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L211-L214)

<a id="binding-20c09af505f0eaed"></a> `SM89_16x8x32_F16E5M2E4M3F16_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，240 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L240-L243)

<a id="binding-11f28064dbb999d7"></a> `SM89_16x8x32_F16E5M2E5M2F16_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，269 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L269-L272)

<a id="binding-edba4dad6150ad7d"></a> `SM89_16x8x32_F32E4M3E4M3F32_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L66-L69)

<a id="binding-679549aa84233e68"></a> `SM89_16x8x32_F32E4M3E5M2F32_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，95 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L95-L98)

<a id="binding-4826effcf35a7f8c"></a> `SM89_16x8x32_F32E5M2E4M3F32_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，153 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L153-L156)

<a id="binding-dab9666ac55274e5"></a> `SM89_16x8x32_F32E5M2E5M2F32_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm89.hpp，124 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm89.hpp#L124-L127)

<a id="binding-41282496bae47b5c"></a> `MMA_Traits`。A 的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,Shape < _4,_2, _2>>, Stride<Stride<_64,_1>,Stride<_16,_8,_256>>>`；B 的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,Shape <_4, _2>>, Stride<Stride<_32,_1>,Stride<_8,_128>>>`；累加器的 lane 与值映射采用 `SM80_16x8_Row`；MMA 逻辑 M/N/K采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits_sm89.hpp，60 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm89.hpp#L60-L66)

<a id="binding-81154b7a638f9bc9"></a> `Mma`。下列对应各自行号的局部作用域。目标架构采用 SM89（源 139 行）；A 元素采用 `float_e4m3_t`（源 126 行）；A 元素采用 `float_e5m2_t`（源 258 行）；B 元素采用 `float_e4m3_t`（源 130 行）；B 元素采用 `float_e5m2_t`（源 196 行）；C 元素采用 `half_t`（源 404 行）；C 元素采用 `float`（源 134 行）；A 的存储布局采用 行主序（源 127 行）；B 的存储布局采用 列主序（源 131 行）；C 的存储布局采用 行主序（源 135 行）；形状采用 16×8×32（源 124 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm89.h，124 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm89.h#L124-L607)

<a id="binding-e0492fdba5c7f58e"></a> `Mma`。下列对应各自行号的局部作用域。目标架构采用 SM89（源 137 行）；A 元素采用 `float_e4m3_t`（源 124 行）；A 元素采用 `float_e5m2_t`（源 256 行）；B 元素采用 `float_e4m3_t`（源 128 行）；B 元素采用 `float_e5m2_t`（源 194 行）；C 元素采用 `half_t`（源 402 行）；C 元素采用 `float`（源 132 行）；A 的存储布局采用 行主序（源 125 行）；B 的存储布局采用 列主序（源 129 行）；C 的存储布局采用 行主序（源 133 行）；形状采用 16×8×32（源 122 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm89.h，122 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm89.h#L122-L605)

<a id="binding-8e917837496c3a65"></a> `SparseMma`。下列对应各自行号的局部作用域。目标架构采用 SM89（源 100 行）；A 元素采用 `float_e4m3_t`（源 85 行）；A 元素采用 `float_e5m2_t`（源 255 行）；B 元素采用 `float_e4m3_t`（源 89 行）；B 元素采用 `float_e5m2_t`（源 174 行）；C 元素采用 `float`（源 93 行）；A 的存储布局采用 行主序（源 86 行）；B 的存储布局采用 列主序（源 90 行）；C 的存储布局采用 行主序（源 94 行）；形状采用 16×8×64（源 83 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sparse_sm89.h，83 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sparse_sm89.h#L83-L355)

<a id="binding-a3b2fa1e2aa18ca3"></a> `SparseMma`。下列对应各自行号的局部作用域。目标架构采用 SM89（源 98 行）；A 元素采用 `float_e4m3_t`（源 83 行）；A 元素采用 `float_e5m2_t`（源 253 行）；B 元素采用 `float_e4m3_t`（源 87 行）；B 元素采用 `float_e5m2_t`（源 172 行）；C 元素采用 `float`（源 91 行）；A 的存储布局采用 行主序（源 84 行）；B 的存储布局采用 列主序（源 88 行）；C 的存储布局采用 行主序（源 92 行）；形状采用 16×8×64（源 81 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sparse_sm89.h，81 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sparse_sm89.h#L81-L353)

[返回SM89 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-ea1f2122a)
