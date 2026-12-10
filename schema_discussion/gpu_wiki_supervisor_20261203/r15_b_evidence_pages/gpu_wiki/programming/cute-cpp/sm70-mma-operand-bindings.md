# SM70 mma · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-79fa0ba4b813e314"></a> `SM70_8x8x4_F16F16F16F16_NN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L118-L121)

<a id="binding-9acbcada294f2801"></a> `SM70_8x8x4_F16F16F16F16_NT`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，86 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L86-L89)

<a id="binding-bdae146927fa5b50"></a> `SM70_8x8x4_F16F16F16F16_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L54-L57)

<a id="binding-bd68ada78655dc60"></a> `SM70_8x8x4_F16F16F16F16_TT`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，150 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L150-L153)

<a id="binding-c45e3bf4eeb9da59"></a> `SM70_8x8x4_F32F16F16F32_NN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 8 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，258 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L258-L261)

<a id="binding-a177b3a05552e33e"></a> `SM70_8x8x4_F32F16F16F32_NT`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 8 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，222 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L222-L225)

<a id="binding-09f877adbc49b48e"></a> `SM70_8x8x4_F32F16F16F32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 8 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，186 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L186-L189)

<a id="binding-7e2deaaa28a2539e"></a> `SM70_8x8x4_F32F16F16F32_TT`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 8 个 `float`；D 结果的寄存器接口采用 8 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm70.hpp，294 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm70.hpp#L294-L297)

<a id="binding-4244034ae3db90a7"></a> `MMA_Traits`。下列对应各自行号的局部作用域。A 的 lane 与值映射采用 `SM70_8x4_Col`（源 90 行）；A 的 lane 与值映射采用 `SM70_8x4_Row`（源 73 行）；B 的 lane 与值映射采用 `SM70_8x4_Col`（源 91 行）；B 的 lane 与值映射采用 `SM70_8x4_Row`（源 74 行）；累加器的 lane 与值映射采用 `SM70_8x8_16b`（源 75 行）；累加器的 lane 与值映射采用 `SM70_8x8_32b`（源 143 行）；MMA 逻辑 M/N/K采用 8×8×4（源 71 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits_sm70.hpp，71 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm70.hpp#L71-L194)

<a id="binding-5332ea3749cc44cb"></a> `Mma`。下列对应各自行号的局部作用域。目标架构采用 SM70（源 95 行）；A 元素采用 `half_t`（源 82 行）；B 元素采用 `half_t`（源 86 行）；C 元素采用 `float`（源 332 行）；C 元素采用 `half_t`（源 90 行）；A 的存储布局采用 列主序（源 83 行）；A 的存储布局采用 行主序（源 201 行）；B 的存储布局采用 列主序（源 87 行）；B 的存储布局采用 行主序（源 146 行）；C 的存储布局采用 行主序（源 91 行）；形状采用 8×8×4（源 80 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm70.h，80 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm70.h#L80-L495)

<a id="binding-048df4ef0aad9d8c"></a> `Mma`。下列对应各自行号的局部作用域。目标架构采用 SM70（源 93 行）；A 元素采用 `half_t`（源 80 行）；B 元素采用 `half_t`（源 84 行）；C 元素采用 `float`（源 330 行）；C 元素采用 `half_t`（源 88 行）；A 的存储布局采用 列主序（源 81 行）；A 的存储布局采用 行主序（源 199 行）；B 的存储布局采用 列主序（源 85 行）；B 的存储布局采用 行主序（源 144 行）；C 的存储布局采用 行主序（源 89 行）；形状采用 8×8×4（源 78 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm70.h，78 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm70.h#L78-L493)

<a id="binding-0046462db0e9af69"></a> `Mma< gemm::GemmShape<16, 16, 4>, 32, half_t, LayoutA, half_t, LayoutB, ElementC, LayoutC, Operator >`。形状采用 16×16×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm70.h，657 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm70.h#L657)

<a id="binding-b010e7ebb7f7bb04"></a> `Mma< gemm::GemmShape<16, 16, 4>, 32, half_t, LayoutA, half_t, LayoutB, ElementC, LayoutC, Operator >`。形状采用 16×16×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm70.h，655 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm70.h#L655)

<a id="binding-29882a287d0fee8e"></a> `Mma< gemm::GemmShape<8, 8, 4>, 8, half_t, layout::RowMajor, half_t, layout::RowMajor, float, layout::RowMajor, OpMultiplyAdd>`。目标架构采用 SM70；A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；形状采用 8×8×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm70.h，559 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm70.h#L559-L574)

<a id="binding-684235632e868953"></a> `Mma< gemm::GemmShape<8, 8, 4>, 8, half_t, layout::RowMajor, half_t, layout::RowMajor, float, layout::RowMajor, OpMultiplyAdd>`。目标架构采用 SM70；A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；形状采用 8×8×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm70.h，557 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/mma_sm70.h#L557-L572)

<a id="binding-a07a8f62bd67ac4c"></a> `Wmma`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。目标架构采用 SM70；A 元素采用 `half_t`；B 元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [wmma_sm70.h，72 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma_sm70.h#L72-L79)

<a id="binding-5b1e3d0fe4a18741"></a> `Wmma`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。目标架构采用 SM70；A 元素采用 `half_t`；B 元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [wmma_sm70.h，70 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/wmma_sm70.h#L70-L77)

[返回SM70 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-94e9adf3e)
