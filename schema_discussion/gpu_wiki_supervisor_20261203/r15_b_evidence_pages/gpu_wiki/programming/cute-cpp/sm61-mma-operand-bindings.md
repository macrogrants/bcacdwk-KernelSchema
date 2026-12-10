# SM61 mma · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-f5dd45577ab6aea8"></a> `SM61_DP2A`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 1 个 `int32_t`；D 结果的寄存器接口采用 1 个 `int32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm61.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm61.hpp#L68-L71)

<a id="binding-a398e9cccc6b146f"></a> `SM61_DP4A`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 1 个 `int32_t`；D 结果的寄存器接口采用 1 个 `int32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm61.hpp，47 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm61.hpp#L47-L50)

<a id="binding-6b7b69d8cfa28dd2"></a> `MMA_Traits`。下列对应各自行号的局部作用域。A 的 lane 与值映射采用 `Layout<Shape<_1,_2>>`（源 68 行）；A 的 lane 与值映射采用 `Layout<Shape<_1,_4>>`（源 51 行）；B 的 lane 与值映射采用 `Layout<Shape<_1,_2>>`（源 69 行）；B 的 lane 与值映射采用 `Layout<Shape<_1,_4>>`（源 52 行）；累加器的 lane 与值映射采用 `Layout<Shape<_1,_1>>`（源 53 行）；MMA 逻辑 M/N/K采用 1×1×2（源 66 行）；MMA 逻辑 M/N/K采用 1×1×4（源 49 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits_sm61.hpp，49 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm61.hpp#L49-L70)

<a id="binding-4370b9243774c9be"></a> `Mma< gemm::GemmShape<1, 1, 2>, 1, int16_t, layout::RowMajor, int16_t, layout::ColumnMajor, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×2。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm61.h#L108-L110)

<a id="binding-98e3c18c2ee01dca"></a> `Mma< gemm::GemmShape<1,1,4>, 1, int8_t, LayoutA, int8_t, LayoutB, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm61.h#L59-L61)

[返回SM61 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-52510397f)
