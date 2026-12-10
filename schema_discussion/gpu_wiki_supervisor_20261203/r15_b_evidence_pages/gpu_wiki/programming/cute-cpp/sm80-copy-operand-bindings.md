# SM80 copy · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-d69b3fbe23c98fb7"></a> `SM80_CP_ASYNC_CACHEALWAYS`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，49 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L49-L50)

<a id="binding-b6aa932c85a82174"></a> `SM80_CP_ASYNC_CACHEALWAYS_ZFILL`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，103 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L103-L104)

<a id="binding-c54bca3d6959c68d"></a> `SM80_CP_ASYNC_CACHEGLOBAL`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，76 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L76-L77)

<a id="binding-05b44e5bbccc3478"></a> `SM80_CP_ASYNC_CACHEGLOBAL_ZFILL`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，133 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L133-L134)

<a id="binding-22fbe4810a938ffe"></a> `Copy_Traits<SM80_CP_ASYNC_CACHEALWAYS<S,D>>`。目标视图采用 `Layout<Shape<_1,Int<sizeof_bits<D>::value>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,Int<sizeof_bits<S>::value>>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm80.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L48-L53)

<a id="binding-124368e9866cc361"></a> `Copy_Traits<SM80_CP_ASYNC_CACHEALWAYS_ZFILL<S,D>>`。目标视图采用 `Layout<Shape<_1,Int<sizeof_bits<D>::value>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,Int<sizeof_bits<S>::value>>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm80.hpp，78 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L78-L83)

<a id="binding-8c7ff30780de7607"></a> `Copy_Traits<SM80_CP_ASYNC_CACHEGLOBAL<S,D>>`。目标视图采用 `Layout<Shape<_1,Int<sizeof_bits<D>::value>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,Int<sizeof_bits<S>::value>>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm80.hpp，63 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L63-L68)

<a id="binding-f84def733043b5dd"></a> `Copy_Traits<SM80_CP_ASYNC_CACHEGLOBAL_ZFILL<S,D>>`。目标视图采用 `Layout<Shape<_1,Int<sizeof_bits<D>::value>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,Int<sizeof_bits<S>::value>>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm80.hpp，126 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L126-L131)

[返回SM80 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-dee710a99)
