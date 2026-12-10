# SM60 conv · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-8957095219392ef6"></a> `depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。下列对应各自行号的局部作用域。累加元素采用 `half_t`（源 145 行）；输出元素采用 `half_t`（源 144 行）；单条指令形状采用 1×1×1（源 176 行）；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`（源 169 行）；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`（源 270 行）；warp tile采用 `gemm::GemmShape<8, groups_per_cta, FilterShape::kCount>`（源 173 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，144 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L144-L273)

<a id="binding-f0ea4df1b61ebd4d"></a> `depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。编译分支 0。累加元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 1×1×1；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，339 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L339-L371)

<a id="binding-89470c8c0e79d13a"></a> `depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60`。下列对应各自行号的局部作用域。累加元素采用 `half_t`（源 128 行）；输出元素采用 `half_t`（源 127 行）；单条指令形状采用 1×1×1（源 159 行）；CTA tile采用 `gemm::GemmShape<ThreadBlockOutputShape::kNHW, groups_per_cta, FilterShape::kCount>`（源 152 行）；warp tile采用 `gemm::GemmShape<16, groups_per_cta, FilterShape::kCount>`（源 358 行）；warp tile采用 `gemm::GemmShape<8, groups_per_cta, FilterShape::kCount>`（源 156 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L127-L462)

[返回SM60 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-b1080d8c2)
