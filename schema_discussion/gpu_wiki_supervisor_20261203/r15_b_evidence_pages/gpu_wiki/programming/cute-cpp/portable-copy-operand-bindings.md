# PORTABLE copy · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-07cd46e6c7d3952b"></a> `Copy_Traits<SM70_RED_ADD_NOFTZ_F16>`。目标视图采用 `Layout<Shape<_1, _16>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _16>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，101 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L101-L107)

<a id="binding-3910024791a1d9f7"></a> `Copy_Traits<SM70_RED_ADD_NOFTZ_F16x2>`。目标视图采用 `Layout<Shape<_1, _32>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _32>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，130 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L130-L136)

<a id="binding-8791c11c63978a34"></a> `Copy_Traits<SM90_RED_ADD_NOFTZ_BF16>`。目标视图采用 `Layout<Shape<_1, _16>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _16>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，226 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L226-L232)

<a id="binding-63000efdb9dcc586"></a> `Copy_Traits<SM90_RED_ADD_NOFTZ_BF16x2>`。目标视图采用 `Layout<Shape<_1, _32>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _32>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，257 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L257-L263)

<a id="binding-401a9853814b0e41"></a> `Copy_Traits<SM90_RED_ADD_NOFTZ_BF16x2_V2>`。目标视图采用 `Layout<Shape<_1, _64>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _64>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，290 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L290-L296)

<a id="binding-cfc1dd7aa8b147be"></a> `Copy_Traits<SM90_RED_ADD_NOFTZ_BF16x2_V4>`。目标视图采用 `Layout<Shape<_1, _128>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _128>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，324 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L324-L330)

<a id="binding-21c1ce8bf5f554d4"></a> `Copy_Traits<SM90_RED_ADD_NOFTZ_F16x2_V2>`。目标视图采用 `Layout<Shape<_1, _64>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _64>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，161 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L161-L167)

<a id="binding-21917749181b586e"></a> `Copy_Traits<SM90_RED_ADD_NOFTZ_F16x2_V4>`。目标视图采用 `Layout<Shape<_1, _128>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _128>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，193 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L193-L199)

<a id="binding-bc82c0ec52f7d76c"></a> `Copy_Traits<TypedAtomicAdd<T>>`。目标视图采用 `Layout<Shape<_1, Int<sizeof_bits<T>::value>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, Int<sizeof_bits<T>::value>>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_red_global.hpp，69 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L69-L74)

<a id="binding-69f613c05cbcaf63"></a> `SM70_RED_ADD_NOFTZ_F16`。D 结果的寄存器接口采用 1 个 `uint16_t`；源端寄存器采用 1 个 `uint16_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，82 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L82-L83)

<a id="binding-3dc2804e3e3c3794"></a> `SM70_RED_ADD_NOFTZ_F16x2`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，111 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L111-L112)

<a id="binding-303bf55ac8cdc2c9"></a> `SM90_RED_ADD_NOFTZ_BF16`。D 结果的寄存器接口采用 1 个 `uint16_t`；源端寄存器采用 1 个 `uint16_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，207 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L207-L208)

<a id="binding-3614d8f198014a8a"></a> `SM90_RED_ADD_NOFTZ_BF16x2`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，238 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L238-L239)

<a id="binding-61b5959d8b7d2e6a"></a> `SM90_RED_ADD_NOFTZ_BF16x2_V2`。D 结果的寄存器接口采用 1 个 `uint64_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，269 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L269-L270)

<a id="binding-586aea3924e035e2"></a> `SM90_RED_ADD_NOFTZ_BF16x2_V4`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，302 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L302-L303)

<a id="binding-e9b5a24bf66edc54"></a> `SM90_RED_ADD_NOFTZ_F16x2_V2`。D 结果的寄存器接口采用 1 个 `uint64_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，140 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L140-L141)

<a id="binding-5121b0bf372fca1c"></a> `SM90_RED_ADD_NOFTZ_F16x2_V4`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，171 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L171-L172)

<a id="binding-3f85cab08007cc72"></a> `TypedAtomicAdd`。D 结果的寄存器接口采用 1 个 `T`；源端寄存器采用 1 个 `T`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_red_global.hpp，57 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_red_global.hpp#L57-L58)

<a id="binding-52341db986ef4de2"></a> `::main`。元素类型采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tiled_copy.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L130)

<a id="binding-051ccfefa1f6b269"></a> `::main`。元素类型采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tiled_copy_if.cu，140 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L140)

<a id="binding-b5bf3bb0ffba65c9"></a> `UniversalCopy`。D 结果的寄存器接口采用 1 个 `D`；源端寄存器采用 1 个 `S`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy.hpp#L48-L49)

<a id="binding-66a90afadc48a2d1"></a> `Copy_Traits<AutoVectorizingCopyWithAssumedAlignment<MaxVecBits>>`。目标视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits.hpp，87 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L87-L92)

<a id="binding-5a1027ac12bbd8c8"></a> `Copy_Traits<UniversalCopy<S,D>>`。目标视图采用 `Layout<Shape<_1,Int<sizeof_bits<D>::value>>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,Int<sizeof_bits<S>::value>>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits.hpp，72 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits.hpp#L72-L77)

[返回PORTABLE copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
