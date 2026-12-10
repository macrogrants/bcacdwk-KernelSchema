# SM75 copy · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-24979fb17049ecef"></a> `SM75_U16x2_LDSM_T`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，143 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L143-L144)

<a id="binding-8532126fa2ee9ffc"></a> `SM75_U16x4_LDSM_T`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，163 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L163-L164)

<a id="binding-f6352b69dc934717"></a> `SM75_U16x8_LDSM_T`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，183 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L183-L184)

<a id="binding-afde6fe3f8358608"></a> `SM75_U32x1_LDSM_N`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，83 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L83-L84)

<a id="binding-1781c27d3be506ed"></a> `SM75_U32x1_MOVM_T`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L203-L204)

<a id="binding-18a90ee42ba5e22c"></a> `SM75_U32x2_LDSM_N`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，103 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L103-L104)

<a id="binding-f6c9889ade405d10"></a> `SM75_U32x4_LDSM_N`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，123 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L123-L124)

<a id="binding-4aa06968c2fa7eaa"></a> `Copy_Traits<SM75_U16x2_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，99 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L99-L106)

<a id="binding-3933d5ff4ae61fd2"></a> `Copy_Traits<SM75_U16x4_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，116 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L116-L123)

<a id="binding-552e7c711f7736b4"></a> `Copy_Traits<SM75_U16x8_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _4>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，133 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L133-L140)

<a id="binding-c05ff3c59aec5937"></a> `Copy_Traits<SM75_U32x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L48-L55)

<a id="binding-2dd581d6235373df"></a> `Copy_Traits<SM75_U32x1_MOVM_T>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，150 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L150-L157)

<a id="binding-3f8225982984c50a"></a> `Copy_Traits<SM75_U32x2_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _2>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L65-L72)

<a id="binding-36e61578440d8f3d"></a> `Copy_Traits<SM75_U32x4_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _4>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，82 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm75.hpp#L82-L89)

[返回SM75 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-165a204da)
