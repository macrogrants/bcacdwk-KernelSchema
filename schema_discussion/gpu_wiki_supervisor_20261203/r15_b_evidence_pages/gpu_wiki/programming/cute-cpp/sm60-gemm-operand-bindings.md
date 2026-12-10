# SM60 gemm · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-1dda474e3103a8d4"></a> `Mma`。C 元素采用 `half_t`；形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，155 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L155-L212)

<a id="binding-b0ebaf4592651b82"></a> `Mma< gemm::GemmShape<1,2,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, layout::RowMajor, OpMultiplyAdd>`。C 元素采用 `half_t`；形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，109 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L109-L111)

<a id="binding-970b39578c423580"></a> `Mma< gemm::GemmShape<2,1,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, OpMultiplyAdd>`。C 元素采用 `half_t`；形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，63 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm60.h#L63-L65)

<a id="binding-4e194a6271c1f62a"></a> `Mma`。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，1134 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L1134-L1139)

<a id="binding-949b421a651ec8e1"></a> `Mma< Shape_, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, arch::OpMultiplyAdd >`。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_sm60.h，1026 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L1026-L1032)

<a id="binding-76eb661b1783a6c3"></a> `Mma`。C 元素采用 `half_t`；形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，155 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L155-L212)

<a id="binding-dccd614cd8b11c16"></a> `Mma< gemm::GemmShape<1,2,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, layout::RowMajor, OpMultiplyAdd>`。C 元素采用 `half_t`；形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，109 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L109-L111)

<a id="binding-00724609c145c1a5"></a> `Mma< gemm::GemmShape<2,1,1>, 1, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, OpMultiplyAdd>`。C 元素采用 `half_t`；形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，63 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm60.h#L63-L65)

<a id="binding-1cd58bd9f05e40b4"></a> `Mma`。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，1117 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L1117-L1122)

<a id="binding-1b0aab024b0d42c8"></a> `Mma`。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm60.h，1117 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L1117-L1122)

<a id="binding-7b5c1642062abe95"></a> `Mma< Shape_, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, arch::OpMultiplyAdd >`。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_sm60.h，1009 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L1009-L1015)

<a id="binding-6c9d1107c9a40e57"></a> `Mma< Shape_, half_t, LayoutA, half_t, LayoutB, half_t, LayoutC, arch::OpMultiplyAdd >`。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_sm60.h，1009 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L1009-L1015)

<a id="binding-6273502418335a42"></a> `conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，50 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L50-L100)

<a id="binding-400a10ce1c8bd9a0"></a> `conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，50 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L50-L100)

<a id="binding-6e85d8e2c92096f5"></a> `depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。下列对应各自行号的局部作用域。累加元素采用 `half_t`（源 145 行）；输出元素采用 `half_t`（源 144 行）；单条指令形状采用 1×1×1（源 176 行）；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`（源 169 行）；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`（源 270 行）；warp tile采用 `gemm::GemmShape<8, groups_per_cta, FilterShape::kCount>`（源 173 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，144 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L144-L273)

<a id="binding-0e8e06113312d620"></a> `depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。编译分支 0。累加元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 1×1×1；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，339 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L339-L371)

<a id="binding-7a1ed3279e34d2d9"></a> `depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。下列对应各自行号的局部作用域。累加元素采用 `half_t`（源 128 行）；输出元素采用 `half_t`（源 127 行）；单条指令形状采用 1×1×1（源 159 行）；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`（源 152 行）；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`（源 358 行）；warp tile采用 `gemm::GemmShape<8, groups_per_cta, FilterShape::kCount>`（源 156 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L127-L462)

<a id="binding-957bafa17bdd5006"></a> `depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，136 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L136-L186)

<a id="binding-890eacf0bc3c0ebb"></a> `depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，136 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L136-L186)

[返回SM60 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-b1080d8c2)
