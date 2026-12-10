# SM75 gemm · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-e041d60c893b835c"></a> `SM75_U16x2_LDSM_T`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，128 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L128-L129)

<a id="binding-c5d30bd67cb55065"></a> `SM75_U16x4_LDSM_T`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，148 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L148-L149)

<a id="binding-d85674d542bf436f"></a> `SM75_U16x8_LDSM_T`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，168 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L168-L169)

<a id="binding-c868dfbe66633ea0"></a> `SM75_U32x1_LDSM_N`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，68 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L68-L69)

<a id="binding-d53db1f470c99965"></a> `SM75_U32x2_LDSM_N`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，88 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L88-L89)

<a id="binding-3a4a313a6d375df9"></a> `SM75_U32x4_LDSM_N`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，108 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm75.hpp#L108-L109)

<a id="binding-a340fde4cd0c833e"></a> `SM75_16x8x8_F32F16F16F32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm75.hpp，54 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm75.hpp#L54-L57)

<a id="binding-49527966c39ce0e1"></a> `SM75_8x8x16_S32S8S8S32_TN`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm75.hpp，90 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm75.hpp#L90-L93)

<a id="binding-f1099f25491c7702"></a> `Copy_Traits<SM75_U16x2_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，99 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm75.hpp#L99-L106)

<a id="binding-f8a2ab48154d3ff7"></a> `Copy_Traits<SM75_U16x4_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，116 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm75.hpp#L116-L123)

<a id="binding-f937a9ca17c98254"></a> `Copy_Traits<SM75_U16x8_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _4>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，133 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm75.hpp#L133-L140)

<a id="binding-4f834bccd1bc73ef"></a> `Copy_Traits<SM75_U32x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，48 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm75.hpp#L48-L55)

<a id="binding-5d3b495e146f5c4e"></a> `Copy_Traits<SM75_U32x2_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _2>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，65 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm75.hpp#L65-L72)

<a id="binding-40030a8d5a352332"></a> `Copy_Traits<SM75_U32x4_LDSM_N>`。目标视图采用 `Layout<Shape <_32,Shape <_32, _4>>, Stride<_32,Stride< _1,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，82 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm75.hpp#L82-L89)

<a id="binding-2e8f9396975ba279"></a> `MMA_Traits`。下列对应各自行号的局部作用域。A 的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,Shape < _2,_2>>, Stride<Stride<_32,_1>,Stride<_16,_8>>>`（源 51 行）；A 的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,_4>, Stride<Stride<_32,_1>,_8>>`（源 71 行）；B 的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,_2>, Stride<Stride<_16,_1>,_8>>`（源 53 行）；B 的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,_4>, Stride<Stride<_32,_1>,_8>>`（源 73 行）；累加器的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,Shape < _2,_2>>, Stride<Stride<_32,_1>,Stride<_16,_8>>>`（源 55 行）；累加器的 lane 与值映射采用 `Layout<Shape <Shape < _4,_8>,_2>, Stride<Stride<_16,_1>,_8>>`（源 75 行）；MMA 逻辑 M/N/K采用 16×8×8（源 49 行）；MMA 逻辑 M/N/K采用 8×8×16（源 69 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits_sm75.hpp，49 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm75.hpp#L49-L75)

<a id="binding-c916f6f5d07ef878"></a> `Mma`。下列对应各自行号的局部作用域。目标架构采用 SM75（源 106 行）；A 元素采用 `half_t`（源 93 行）；A 元素采用 `int4b_t`（源 717 行）；A 元素采用 `int8_t`（源 225 行）；A 元素采用 `uint1b_t`（源 1209 行）；A 元素采用 `uint4b_t`（源 777 行）；A 元素采用 `uint8_t`（源 285 行）；B 元素采用 `half_t`（源 97 行）；B 元素采用 `int4b_t`（源 721 行）；B 元素采用 `int8_t`（源 229 行）；B 元素采用 `uint1b_t`（源 1213 行）；B 元素采用 `uint4b_t`（源 841 行）；B 元素采用 `uint8_t`（源 349 行）；C 元素采用 `float`（源 167 行）；C 元素采用 `half_t`（源 101 行）；C 元素采用 `int`（源 233 行）；A 的存储布局采用 行主序（源 94 行）；B 的存储布局采用 列主序（源 98 行）；C 的存储布局采用 行主序（源 102 行）；形状采用 16×8×8（源 91 行）；形状采用 8×8×16（源 223 行）；形状采用 8×8×32（源 715 行）；形状采用 8×8×128（源 1207 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm75.h，91 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm75.h#L91-L1222)

<a id="binding-746095aa63868acd"></a> `Wmma`。编译分支 defined(CUTLASS_ARCH_WMMA_SM75_ENABLED)。下列对应各自行号的局部作用域。目标架构采用 SM75（源 78 行）；A 元素采用 `int4b_t`（源 71 行）；A 元素采用 `uint1b_t`（源 150 行）；B 元素采用 `int4b_t`（源 73 行）；B 元素采用 `uint1b_t`（源 152 行）；C 元素采用 `int32_t`（源 75 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [wmma_sm75.h，71 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/wmma_sm75.h#L71-L157)

<a id="binding-5989dcd46a8423c9"></a> `DefaultMmaCore`。下列对应各自行号的局部作用域。A 元素采用 `float`（源 635 行）；B 元素采用 `float`（源 637 行）；C 元素采用 `float`（源 639 行）；A 的存储布局采用 列主序（源 95 行）；A 的存储布局采用 `layout::ColumnMajorInterleaved<InterleavedK>`（源 1172 行）；A 的存储布局采用 行主序（源 231 行）；B 的存储布局采用 列主序（源 233 行）；B 的存储布局采用 行主序（源 97 行）；B 的存储布局采用 `layout::RowMajorInterleaved<InterleavedK>`（源 1174 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_mma_core_sm75.h，95 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L95-L1174)

<a id="binding-c778d04e9e2b3cd5"></a> `ColumnMajorTensorOpMultiplicandCongruous`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，452 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L452)

<a id="binding-ea3b7325393a5fbb"></a> `ColumnMajorTensorOpMultiplicandCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，763 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L763)

<a id="binding-4f487fba693a7e87"></a> `RowMajorTensorOpMultiplicandCongruous`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，557 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L557)

<a id="binding-1af509132ddf482c"></a> `RowMajorTensorOpMultiplicandCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，864 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L864)

<a id="binding-d7f36823eb8e0a5b"></a> `TensorOpMultiplicand`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，68 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L68)

<a id="binding-2eb51ce0bf010dae"></a> `TensorOpMultiplicandColumnMajorInterleaved`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，965 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L965)

<a id="binding-dfec484382ccd385"></a> `TensorOpMultiplicandCongruous`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，241 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L241)

<a id="binding-93b6937b1b23453d"></a> `TensorOpMultiplicandCongruous<32, Crosswise>`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，342 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L342)

<a id="binding-400a9b5745a1de5c"></a> `TensorOpMultiplicandCrosswise`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，661 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L661)

<a id="binding-124e761e4fd5d00e"></a> `TensorOpMultiplicandRowMajorInterleaved`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm75.h，1070 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L1070)

<a id="binding-58d39b6744cd6a0d"></a> `::run_fused_conv2d_fprop_optimized_f16_sm75_rf_res`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_rf.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L147-L163)

<a id="binding-3003242834967a97"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm75`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_rf.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L64-L79)

<a id="binding-e805eff131c1f85a"></a> `::run_fused_conv2d_fprop_optimized_f16_sm75_shmem`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_shmem.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L147-L163)

<a id="binding-5b64a7a7fabf037f"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm75`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_shmem.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L64-L79)

<a id="binding-627135237d5d0d71"></a> `::run_fused_conv2d_fprop_optimized_s8_sm75_rf_res`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_rf.cu，148 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L148-L164)

<a id="binding-d975ebb62d63fac3"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm75`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_rf.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L64-L79)

<a id="binding-daa252dfb41d7ee7"></a> `::run_fused_conv2d_fprop_optimized_s8_sm75_shmem`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_shmem.cu，146 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L146-L162)

<a id="binding-a59e787e464590b2"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm75`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_shmem.cu，63 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L63-L78)

<a id="binding-e24f621c0410ade6"></a> `::run_fused_gemm_f16_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_rf.cu，131 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L131-L145)

<a id="binding-aadb00250cd55f01"></a> `::run_fused_gemm_f16_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_rf.cu，131 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L131-L145)

<a id="binding-f755a695d0fdcc0f"></a> `::run_nonfused_gemm_f16`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L54-L67)

<a id="binding-09c921aabdc591ef"></a> `::run_nonfused_gemm_f16`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L54-L67)

<a id="binding-e2deae2c22972c7a"></a> `::run_fused_gemm_f16_shmem`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_shmem.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L130-L144)

<a id="binding-4e88b2a1cbc76dc2"></a> `::run_fused_gemm_f16_shmem`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_shmem.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L130-L144)

<a id="binding-94d153f444815c76"></a> `::run_nonfused_gemm_f16`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_shmem.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L54-L67)

<a id="binding-5a65b8bc88274536"></a> `::run_nonfused_gemm_f16`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm75_shmem.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L54-L67)

<a id="binding-9e20c47b7e75b2f6"></a> `::run_fused_gemm_s8_rf_res`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_rf.cu，131 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L131-L145)

<a id="binding-76fe5565299d50b9"></a> `::run_fused_gemm_s8_rf_res`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_rf.cu，131 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L131-L145)

<a id="binding-732c9c92f3a94af9"></a> `::run_nonfused_gemm_s8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L54-L67)

<a id="binding-6bd8519bcbad5a57"></a> `::run_nonfused_gemm_s8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L54-L67)

<a id="binding-cf2a3fd1976d374a"></a> `::run_fused_gemm_s8_shmem`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_shmem.cu，129 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L129-L143)

<a id="binding-ad16c5e41796014d"></a> `::run_fused_gemm_s8_shmem`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_shmem.cu，129 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L129-L143)

<a id="binding-b84c2d5e85e461cf"></a> `::run_nonfused_gemm_s8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_shmem.cu，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L53-L66)

<a id="binding-e9b444cf8b970f9c"></a> `::run_nonfused_gemm_s8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm75_shmem.cu，53 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L53-L66)

<a id="binding-ccfaae85596aa1c5"></a> `SM75_U16x2_LDSM_T`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，128 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L128-L129)

<a id="binding-bb1f83e274637e7c"></a> `SM75_U16x2_LDSM_T`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，143 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L143-L144)

<a id="binding-6b30705471ddfe41"></a> `SM75_U16x4_LDSM_T`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，148 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L148-L149)

<a id="binding-c47c9b766ea12882"></a> `SM75_U16x4_LDSM_T`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，163 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L163-L164)

<a id="binding-74caf8edd160ea02"></a> `SM75_U16x8_LDSM_T`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，168 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L168-L169)

<a id="binding-2ab3b217e3ad229e"></a> `SM75_U16x8_LDSM_T`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，183 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L183-L184)

<a id="binding-2778608f415816e0"></a> `SM75_U32x1_LDSM_N`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L68-L69)

<a id="binding-ccd371a6a502dac6"></a> `SM75_U32x1_LDSM_N`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，83 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L83-L84)

<a id="binding-f6898ba0165c82cf"></a> `SM75_U32x1_MOVM_T`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，203 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L203-L204)

<a id="binding-84656b371fdd0dc8"></a> `SM75_U32x2_LDSM_N`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，88 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L88-L89)

<a id="binding-dbee92ff5fddfd6b"></a> `SM75_U32x2_LDSM_N`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，103 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L103-L104)

<a id="binding-c1ebe6fdbf080f8c"></a> `SM75_U32x4_LDSM_N`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，108 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm75.hpp#L108-L109)

<a id="binding-8bb81945751daf76"></a> `SM75_U32x4_LDSM_N`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint128_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm75.hpp，123 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm75.hpp#L123-L124)

<a id="binding-2bbd9230aed789fc"></a> `SM75_16x8x8_F32F16F16F32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm75.hpp，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm75.hpp#L54-L57)

<a id="binding-514d3735e09a8b86"></a> `SM75_8x8x16_S32S8S8S32_TN`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm75.hpp，90 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm75.hpp#L90-L93)

<a id="binding-f6a5816e90b9d87b"></a> `Copy_Traits<SM75_U16x2_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，99 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm75.hpp#L99-L106)

<a id="binding-4730247ac29fede5"></a> `Copy_Traits<SM75_U16x2_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，99 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm75.hpp#L99-L106)

<a id="binding-eba69f0e29dc1fbc"></a> `Copy_Traits<SM75_U16x4_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，116 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm75.hpp#L116-L123)

<a id="binding-2cc73e0bbc8d33a1"></a> `Copy_Traits<SM75_U16x4_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _2>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _16,_2>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，116 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm75.hpp#L116-L123)

<a id="binding-816f1d04aab2cfcc"></a> `Copy_Traits<SM75_U16x8_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _4>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，133 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm75.hpp#L133-L140)

<a id="binding-44b12d1eb33a9430"></a> `Copy_Traits<SM75_U16x8_LDSM_T>`。目标视图采用 `Layout<Shape <Shape < _4, _8>,Shape <_16, _2, _4>>, Stride<Stride<_256,_16>,Stride< _1,_128,_1024>>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape < _32,_128>, Stride<_128, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，133 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm75.hpp#L133-L140)

<a id="binding-9f1fb019fd035b4c"></a> `Copy_Traits<SM75_U32x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm75.hpp#L48-L55)

<a id="binding-1dfd104a736d9eba"></a> `Copy_Traits<SM75_U32x1_LDSM_N>`。目标视图采用 `Layout<Shape <_32,_32>, Stride<_32, _1>>`；参照视图采用 `DstLayout`；源端视图采用 `Layout<Shape <Shape < _8,_4>,_128>, Stride<Stride<_128,_0>, _1>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm75.hpp，48 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm75.hpp#L48-L55)

[返回SM75 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-165a204da)
