# SM61 gemm · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-92bab623598d1a30"></a> `SM61_DP2A`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 1 个 `int32_t`；D 结果的寄存器接口采用 1 个 `int32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm61.hpp，68 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm61.hpp#L68-L71)

<a id="binding-d71d480cdace7cf2"></a> `SM61_DP4A`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 1 个 `int32_t`；D 结果的寄存器接口采用 1 个 `int32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm61.hpp，47 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm61.hpp#L47-L50)

<a id="binding-dd20d9dd20aaa909"></a> `MMA_Traits`。下列对应各自行号的局部作用域。A 的 lane 与值映射采用 `Layout<Shape<_1,_2>>`（源 68 行）；A 的 lane 与值映射采用 `Layout<Shape<_1,_4>>`（源 51 行）；B 的 lane 与值映射采用 `Layout<Shape<_1,_2>>`（源 69 行）；B 的 lane 与值映射采用 `Layout<Shape<_1,_4>>`（源 52 行）；累加器的 lane 与值映射采用 `Layout<Shape<_1,_1>>`（源 53 行）；MMA 逻辑 M/N/K采用 1×1×2（源 66 行）；MMA 逻辑 M/N/K采用 1×1×4（源 49 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits_sm61.hpp，49 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm61.hpp#L49-L70)

<a id="binding-6961f66615e86c5c"></a> `Mma< gemm::GemmShape<1, 1, 2>, 1, int16_t, layout::RowMajor, int16_t, layout::ColumnMajor, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×2。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，108 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm61.h#L108-L110)

<a id="binding-d29163d3e2df941b"></a> `Mma< gemm::GemmShape<1,1,4>, 1, int8_t, LayoutA, int8_t, LayoutB, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，59 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm61.h#L59-L61)

<a id="binding-73e88651410df88b"></a> `Mma< Shape_, int8_t, layout::ColumnMajor, int8_t, layout::RowMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, int8_t>`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；C 元素采用 `int32_t`；A 的存储布局采用 列主序；B 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，188 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm61.h#L188-L200)

<a id="binding-be6838cef3c6a883"></a> `Mma< Shape_, int8_t, layout::RowMajor, int8_t, layout::ColumnMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, bool>`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；C 元素采用 `int32_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，73 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm61.h#L73-L85)

<a id="binding-a10ce4156e6a5d24"></a> `SM61_DP2A`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 1 个 `int32_t`；D 结果的寄存器接口采用 1 个 `int32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm61.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm61.hpp#L68-L71)

<a id="binding-3f61594b71fa371b"></a> `SM61_DP4A`。A 输入的寄存器接口采用 1 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 1 个 `int32_t`；D 结果的寄存器接口采用 1 个 `int32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm61.hpp，47 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm61.hpp#L47-L50)

<a id="binding-bf779f530be09255"></a> `MMA_Traits`。下列对应各自行号的局部作用域。A 的 lane 与值映射采用 `Layout<Shape<_1,_2>>`（源 68 行）；A 的 lane 与值映射采用 `Layout<Shape<_1,_4>>`（源 51 行）；B 的 lane 与值映射采用 `Layout<Shape<_1,_2>>`（源 69 行）；B 的 lane 与值映射采用 `Layout<Shape<_1,_4>>`（源 52 行）；累加器的 lane 与值映射采用 `Layout<Shape<_1,_1>>`（源 53 行）；MMA 逻辑 M/N/K采用 1×1×2（源 66 行）；MMA 逻辑 M/N/K采用 1×1×4（源 49 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits_sm61.hpp，49 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm61.hpp#L49-L70)

<a id="binding-f96fac7cdda7320c"></a> `Mma< gemm::GemmShape<1, 1, 2>, 1, int16_t, layout::RowMajor, int16_t, layout::ColumnMajor, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×2。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，108 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm61.h#L108-L110)

<a id="binding-a4477d832cf4cf53"></a> `Mma< gemm::GemmShape<1,1,4>, 1, int8_t, LayoutA, int8_t, LayoutB, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，59 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm61.h#L59-L61)

<a id="binding-d0f54cd01ec6a313"></a> `Mma< Shape_, int8_t, layout::ColumnMajor, int8_t, layout::RowMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, int8_t>`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；C 元素采用 `int32_t`；A 的存储布局采用 列主序；B 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，188 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm61.h#L188-L200)

<a id="binding-6ee3456fae731f96"></a> `Mma< Shape_, int8_t, layout::ColumnMajor, int8_t, layout::RowMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, int8_t>`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；C 元素采用 `int32_t`；A 的存储布局采用 列主序；B 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，188 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm61.h#L188-L200)

<a id="binding-2d41c4199ce82469"></a> `Mma< Shape_, int8_t, layout::RowMajor, int8_t, layout::ColumnMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, bool>`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；C 元素采用 `int32_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm61.h#L73-L85)

<a id="binding-8307d550cab7ea6f"></a> `Mma< Shape_, int8_t, layout::RowMajor, int8_t, layout::ColumnMajor, int32_t, LayoutC_, arch::OpMultiplyAdd, bool>`。A 元素采用 `int8_t`；B 元素采用 `int8_t`；C 元素采用 `int32_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm61.h，73 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm61.h#L73-L85)

<a id="binding-8c278abde55cda0d"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，133 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L133)

<a id="binding-9853f8f5496055e1"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，133 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L133)

<a id="binding-aeba2e449b23f5a8"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，139 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L139)

<a id="binding-5a2896fdafa4a9b6"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，139 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L139)

<a id="binding-e6fcf6c78ef9365c"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L127)

<a id="binding-528021855d38ddc9"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L127)

<a id="binding-1c68cdbd277e6f6d"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，93 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L93)

<a id="binding-1af8543683724274"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，93 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L93)

<a id="binding-af708759c49ffadf"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，99 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L99)

<a id="binding-de2e7c40dbd406b8"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，99 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L99)

<a id="binding-02a71441d588852d"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，87 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L87)

<a id="binding-be2604df0b27e637"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，87 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L87)

<a id="binding-713959765aea9957"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，113 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L113)

<a id="binding-ab49a264e44ce33e"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，113 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L113)

<a id="binding-56124bc5333657ea"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，119 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L119)

<a id="binding-60172af6b209b1a8"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，119 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L119)

<a id="binding-8692758669f8c993"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L107)

<a id="binding-a0d2071621bea3b3"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，107 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L107)

<a id="binding-7bbb280214dcabd3"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，153 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L153)

<a id="binding-ba9d6cc194ceef57"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a / 256x128x64_64x64x4`。warp tile采用 64×64×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，153 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L153)

<a id="binding-5d6ef348420207eb"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，159 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L159)

<a id="binding-7c24dc196a26eb22"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a / 256x256x16_128x64x4`。warp tile采用 128×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，159 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L159)

<a id="binding-eda837bbf73cd3cb"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L147)

<a id="binding-52dea52b463feaaa"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a / 64x64x16_64x64x4`。warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L147)

<a id="binding-3a9ed8f06cc045eb"></a> `simt_int8_igemm_sm61`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L55-L58)

<a id="binding-a047b0be71febed1"></a> `simt_int8_igemm_sm61`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 1×1×4。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [simt_int8_igemm_sm61.cu，55 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61.cu#L55-L58)

<a id="binding-1fa13701352d8c02"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，131 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L131-L133)

<a id="binding-1a7d164e2a9fe017"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，131 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L131-L133)

<a id="binding-20a3ca1304e4e307"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L59-L61)

<a id="binding-862c05337a6063bd"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，59 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L59-L61)

<a id="binding-902771d6912f20ba"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，167 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L167-L169)

<a id="binding-91c63803d9b51b72"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，167 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L167-L169)

<a id="binding-0650e8551d0382a1"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int32_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L95-L97)

<a id="binding-1ccc1288ef4c900f"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_perf / 128x256x32_64x64x8`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int32_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_perf.cu，95 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_perf.cu#L95-L97)

<a id="binding-2a7ba2643329d537"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，247 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L247-L249)

<a id="binding-b0f8f09f080759af"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，247 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L247-L249)

<a id="binding-b96bfe83004a1356"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，279 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L279-L281)

<a id="binding-c226bb6d35f04f0a"></a> `SM61_Device_Gemm_s8n_s8n_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，279 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L279-L281)

<a id="binding-f2c50aafbf7726df"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，55 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L55-L57)

<a id="binding-b3311eb7b8c22b8e"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L55-L57)

<a id="binding-7901da305876c270"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，87 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L87-L89)

<a id="binding-65735d5feff70e48"></a> `SM61_Device_Gemm_s8n_s8t_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，87 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L87-L89)

<a id="binding-12f0f7a123061741"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，119 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L119-L121)

<a id="binding-c01f92ea93006315"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，119 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L119-L121)

<a id="binding-0db6aa0163b8bfbf"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，151 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L151-L153)

<a id="binding-83402d3bd3ef746f"></a> `SM61_Device_Gemm_s8t_s8n_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，151 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L151-L153)

<a id="binding-d91c2f6d9265fcf4"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，183 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L183-L185)

<a id="binding-79465b12bf696b0e"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k / 32x32x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，183 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L183-L185)

<a id="binding-5bd5d2bef0cac7ca"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，215 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L215-L217)

<a id="binding-ab8b63db92d4a86d"></a> `SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k / 32x64x128_32x32x4`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [simt_int8_igemm_sm61_sliced_k.cu，215 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_int8_igemm_sm61_sliced_k.cu#L215-L217)

[返回SM61 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-52510397f)
