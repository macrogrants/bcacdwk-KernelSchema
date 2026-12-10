# SM50 copy · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-4b9ee678c25e80aa"></a> `SM50_Shuffle_U32_2x2Trans_XOR1`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm50.hpp，46 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm50.hpp#L46-L47)

<a id="binding-2a9ff5daee7e7596"></a> `SM50_Shuffle_U32_2x2Trans_XOR4`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm50.hpp，74 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm50.hpp#L74-L75)

<a id="binding-2fb1de10e438d025"></a> `Copy_Traits<SM50_Shuffle_U32_2x2Trans_XOR1>`。目标视图采用 `Layout<Shape <Shape < _2, _16>,Shape <_32, _2>>, Stride<Stride<_32, _128>,Stride< _1, _64>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape <_32,_64>, Stride<_64, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm50.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm50.hpp#L48-L55)

<a id="binding-bde0d0a21c402ed7"></a> `Copy_Traits<SM50_Shuffle_U32_2x2Trans_XOR4>`。目标视图采用 `Layout<Shape <Shape < _4, _2, _4>, Shape<_32, _2>>, Stride<Stride<_64, _32, _512>,Stride< _1, _256>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape <_32,_64>, Stride<_64, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm50.hpp，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm50.hpp#L65-L72)

[返回SM50 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-af4ac366c)
