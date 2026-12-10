# SM90 copy · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-599a827af257632d"></a> `Copy_Traits<SM90_BULK_COPY_AUTO, OpArgs...>`。目标视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，648 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L648-L652)

<a id="binding-eebbffb8ac74e439"></a> `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，555 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L555-L559)

<a id="binding-5cb053531d0675b8"></a> `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，618 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L618-L622)

<a id="binding-3f1758a21fd38140"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，106 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L106-L110)

<a id="binding-937ad00d353e2832"></a> `Copy_Traits<SM90_TMA_LOAD::PREFETCH, NumBitsPerTMA, Args...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，210 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L210-L214)

<a id="binding-6e9fd70c5dc5c2a3"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，264 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L264-L268)

<a id="binding-1147b14d04bc695c"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，328 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L328-L332)

<a id="binding-2135f16e9f8848c3"></a> `Copy_Traits<SM90_TMA_LOAD_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，179 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L179-L183)

<a id="binding-d3574ddb31a00f00"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，478 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L478-L483)

<a id="binding-4d19dc4e6bf852ce"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，366 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L366-L370)

<a id="binding-8ab0cbbb2095fe63"></a> `Copy_Traits<SM90_TMA_STORE_PTR, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，432 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L432-L436)

<a id="binding-10d273028847dbcc"></a> `SM90_MULTIMEM_LDREDUCE_BF16x8`。D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90_multimem.hpp，76 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L76)

<a id="binding-f4af5aae5ea5c379"></a> `SM90_MULTIMEM_LDREDUCE_F16x8`。D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90_multimem.hpp，35 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L35)

<a id="binding-d931a9239e7fe568"></a> `SM90_MULTIMEM_ST_BF16x8`。源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90_multimem.hpp，95 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L95)

<a id="binding-2fcc5e70eb3673f5"></a> `SM90_MULTIMEM_ST_F16x8`。源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90_multimem.hpp，54 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_sm90_multimem.hpp#L54)

<a id="binding-6a40c20933fd304c"></a> `Copy_Traits<SM90_MULTIMEM_LDREDUCE_BF16x8>`。目标视图采用 `SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _128>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_multimem.hpp，96 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L96-L100)

<a id="binding-13af8a52e10fa6fc"></a> `Copy_Traits<SM90_MULTIMEM_LDREDUCE_F16x8>`。目标视图采用 `SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _128>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_multimem.hpp，83 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L83-L87)

<a id="binding-70f5e04ae837dc51"></a> `Copy_Traits<SM90_MULTIMEM_ST_BF16x8>`。目标视图采用 `SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _128>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_multimem.hpp，123 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L123-L127)

<a id="binding-0bacb869f0b3a320"></a> `Copy_Traits<SM90_MULTIMEM_ST_F16x8>`。目标视图采用 `SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, _128>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_multimem.hpp，111 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L111-L115)

<a id="binding-094a8167cf4ece4b"></a> `SM90_U16x2_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90.hpp，102 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L102-L103)

<a id="binding-339db689bde06f2a"></a> `SM90_U16x4_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90.hpp，122 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L122-L123)

<a id="binding-3f113b34c666988f"></a> `SM90_U16x8_STSM_T`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90.hpp，142 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L142-L143)

<a id="binding-4bc2bb4a9c2059aa"></a> `SM90_U32x1_STSM_N`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90.hpp，42 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L42-L43)

<a id="binding-379165e93f637f09"></a> `SM90_U32x2_STSM_N`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90.hpp，62 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L62-L63)

<a id="binding-bbade0851c6218c7"></a> `SM90_U32x4_STSM_N`。D 结果的寄存器接口采用 1 个 `uint128_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm90.hpp，82 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L82-L83)

<a id="binding-5de1d7062960ae78"></a> `Copy_Traits<SM90_U16x2_STSM_T>`。目标视图采用 `typename Copy_Traits<SM75_U16x2_LDSM_T>::SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `typename Copy_Traits<SM75_U16x2_LDSM_T>::DstLayout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90.hpp，94 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90.hpp#L94-L99)

<a id="binding-bad6833511fb16cf"></a> `Copy_Traits<SM90_U16x4_STSM_T>`。目标视图采用 `typename Copy_Traits<SM75_U16x4_LDSM_T>::SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `typename Copy_Traits<SM75_U16x4_LDSM_T>::DstLayout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90.hpp，109 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90.hpp#L109-L114)

<a id="binding-200be2288634df59"></a> `Copy_Traits<SM90_U16x8_STSM_T>`。目标视图采用 `typename Copy_Traits<SM75_U16x8_LDSM_T>::SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `typename Copy_Traits<SM75_U16x8_LDSM_T>::DstLayout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90.hpp，124 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90.hpp#L124-L129)

<a id="binding-b7ecf941fc0d4788"></a> `Copy_Traits<SM90_U32x1_STSM_N>`。目标视图采用 `typename Copy_Traits<SM75_U32x1_LDSM_N>::SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `typename Copy_Traits<SM75_U32x1_LDSM_N>::DstLayout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90.hpp，49 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90.hpp#L49-L54)

<a id="binding-e1e23db190e8fc3e"></a> `Copy_Traits<SM90_U32x2_STSM_N>`。目标视图采用 `typename Copy_Traits<SM75_U32x2_LDSM_N>::SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `typename Copy_Traits<SM75_U32x2_LDSM_N>::DstLayout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90.hpp，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90.hpp#L64-L69)

<a id="binding-73e3e7f9319ec14a"></a> `Copy_Traits<SM90_U32x4_STSM_N>`。目标视图采用 `typename Copy_Traits<SM75_U32x4_LDSM_N>::SrcLayout`；参照视图采用 `SrcLayout`；源端视图采用 `typename Copy_Traits<SM75_U32x4_LDSM_N>::DstLayout`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90.hpp，79 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90.hpp#L79-L84)

<a id="binding-d25a9f9e9cf74eff"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL, NumBitsPerTMA, TMATensor>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，117 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L117-L121)

<a id="binding-6c8891cb9f8d934a"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL, NumBitsPerTMA, TMATensor>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，117 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L117-L121)

<a id="binding-fc374ee5b5517223"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL::PREFETCH, NumBitsPerTMA, Args...>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，199 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L199-L203)

<a id="binding-40c4c355a87c181a"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL::PREFETCH, NumBitsPerTMA, Args...>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，199 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L199-L203)

<a id="binding-6c13aa99171e936b"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL_MULTICAST, NumBitsPerTMA, TMATensor>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，229 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L229-L233)

<a id="binding-b7042ecd51281782"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL_MULTICAST, NumBitsPerTMA, TMATensor>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，229 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L229-L233)

<a id="binding-53a1863d17491537"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL_MULTICAST_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，289 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L289-L293)

<a id="binding-fc1c0c8dfc6449ab"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL_MULTICAST_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，289 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L289-L293)

<a id="binding-22be77c74a228d0b"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，180 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L180-L184)

<a id="binding-cc8c509c8cb650ff"></a> `Copy_Traits<SM90_TMA_LOAD_IM2COL_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1, NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，180 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L180-L184)

<a id="binding-aa41b60f8b77674c"></a> `Copy_Traits<SM90_TMA_STORE_IM2COL, NumBitsPerTMA, TMATensor>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，314 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L314-L319)

<a id="binding-ce0d8a6b3844825a"></a> `Copy_Traits<SM90_TMA_STORE_IM2COL, NumBitsPerTMA, TMATensor>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_im2col.hpp，314 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L314-L319)

<a id="binding-7558cd7359db2c2d"></a> `Copy_Traits<SM90_BULK_COPY_AUTO, OpArgs...>`。目标视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，643 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L643-L647)

<a id="binding-c86573615a28206e"></a> `Copy_Traits<SM90_BULK_COPY_AUTO, OpArgs...>`。目标视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，643 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L643-L647)

<a id="binding-f760da28a54e0e87"></a> `Copy_Traits<SM90_BULK_COPY_AUTO, OpArgs...>`。目标视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,_1>, Stride<_0,_0>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，649 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L649-L653)

<a id="binding-309c257f5b24041a"></a> `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，550 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L550-L554)

<a id="binding-d568f536ffcc4e76"></a> `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，550 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L550-L554)

<a id="binding-26885386416452dd"></a> `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，556 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L556-L560)

<a id="binding-82e53c21c0b83abc"></a> `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，613 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L613-L617)

<a id="binding-01b5f9105c880e89"></a> `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，613 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L613-L617)

<a id="binding-561e2fa2c12184f3"></a> `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，619 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L619-L623)

<a id="binding-4080b9cb38ba0e86"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，102 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L102-L106)

<a id="binding-67fa0374258619b2"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，102 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L102-L106)

<a id="binding-a1b5ba9d274d0a87"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L107-L111)

<a id="binding-587eeb33d2a85eea"></a> `Copy_Traits<SM90_TMA_LOAD::PREFETCH, NumBitsPerTMA, Args...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，206 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L206-L210)

<a id="binding-7c02ec660683021c"></a> `Copy_Traits<SM90_TMA_LOAD::PREFETCH, NumBitsPerTMA, Args...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，206 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L206-L210)

<a id="binding-7587c87af4fc6553"></a> `Copy_Traits<SM90_TMA_LOAD::PREFETCH, NumBitsPerTMA, Args...>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，211 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L211-L215)

<a id="binding-38c490f1f767642d"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，260 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L260-L264)

<a id="binding-4ee89f2e6f17169d"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，260 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L260-L264)

<a id="binding-0f96c9d579e7ca4d"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，265 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L265-L269)

<a id="binding-6a439c8e8f88088e"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，324 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L324-L328)

<a id="binding-858088fef54f6a65"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，324 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L324-L328)

<a id="binding-a5d1fa7692fa9f86"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，329 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L329-L333)

<a id="binding-793c530829608179"></a> `Copy_Traits<SM90_TMA_LOAD_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，175 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L175-L179)

<a id="binding-8294322af6db99b3"></a> `Copy_Traits<SM90_TMA_LOAD_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，175 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L175-L179)

<a id="binding-d5f059efb8344b7e"></a> `Copy_Traits<SM90_TMA_LOAD_OP, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，180 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L180-L184)

<a id="binding-669d58ea4109eee3"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，474 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L474-L479)

<a id="binding-b546baf0b74747c5"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，474 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L474-L479)

<a id="binding-66cbad3781b8c702"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，479 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L479-L484)

<a id="binding-9dcec27a229c0e02"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，362 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L362-L366)

<a id="binding-0d4791dec18b7d30"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，362 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L362-L366)

<a id="binding-aff938f5b5a21f9b"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，367 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L367-L371)

<a id="binding-c653855792738bf8"></a> `Copy_Traits<SM90_TMA_STORE_PTR, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，428 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L428-L432)

<a id="binding-fd7af8bcbdbf092a"></a> `Copy_Traits<SM90_TMA_STORE_PTR, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，428 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L428-L432)

[返回SM90 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
