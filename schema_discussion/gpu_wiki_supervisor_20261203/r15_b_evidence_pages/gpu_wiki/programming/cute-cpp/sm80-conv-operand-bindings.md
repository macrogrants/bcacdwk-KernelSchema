# SM80 conv · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-c79f809da246068e"></a> `::run_fused_conv2d_fprop_optimized_f16_sm80_rf_res`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_rf.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L147-L163)

<a id="binding-704d6241dd68c03c"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm80`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_rf.cu，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L65-L80)

<a id="binding-908a066ff4238ab9"></a> `::run_fused_conv2d_fprop_optimized_f16_sm80_shmem`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_shmem.cu，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L148-L164)

<a id="binding-eb2f9acf339233f4"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm80`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_shmem.cu，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L65-L80)

<a id="binding-6db1dc11d731c04d"></a> `::run_fused_conv2d_fprop_optimized_s8_sm80_rf_res`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_rf.cu，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L148-L164)

<a id="binding-a6051731f9264ca6"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm80`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_rf.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L64-L79)

<a id="binding-f6838314dff74be6"></a> `::run_fused_conv2d_fprop_optimized_s8_sm80_shmem`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_shmem.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L147-L163)

<a id="binding-29a7a67573f0f6df"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm80`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_shmem.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L64-L79)

<a id="binding-99a5f4c89ab84f31"></a> `conv2d_fprop_few_channels_f16nhwc_f16nhwc_f16nhwc_tensor_op_f32_sm80`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_few_channels_f16nhwc_f16nhwc_f16nhwc_tensor_op_f32_sm80.cu，117 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_few_channels_f16nhwc_f16nhwc_f16nhwc_tensor_op_f32_sm80.cu#L117-L262)

<a id="binding-443e81187f90fdbd"></a> `conv2d_fprop_fixed_channels_f16nhwc_f16nhwc_f16nhwc_tensor_op_f32_sm80`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_fixed_channels_f16nhwc_f16nhwc_f16nhwc_tensor_op_f32_sm80.cu，101 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_fixed_channels_f16nhwc_f16nhwc_f16nhwc_tensor_op_f32_sm80.cu#L101-L199)

<a id="binding-4a7cb325f7c88e39"></a> `::Conv2dFpropSM80TestResidualBlock`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`；D 元素采用 `ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_with_broadcast_simt_sm80.cu，108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_simt_sm80.cu#L108-L113)

<a id="binding-847ddccf78a67c83"></a> `conv2d_fprop_with_broadcast_simt_sm80`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_with_broadcast_simt_sm80.cu，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_simt_sm80.cu#L53-L57)

<a id="binding-320238f5c6f89a30"></a> `::Conv3dFpropSM80TestResidualBlock`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`；D 元素采用 `ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv3d_fprop_with_broadcast_simt_sm80.cu，108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_fprop_with_broadcast_simt_sm80.cu#L108-L113)

<a id="binding-1bc642a8a1b78f10"></a> `conv3d_fprop_with_broadcast_simt_sm80`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv3d_fprop_with_broadcast_simt_sm80.cu，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_fprop_with_broadcast_simt_sm80.cu#L53-L57)

<a id="binding-8075e281a0e83644"></a> `::Deconv2dSM80TestResidualBlock`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`；D 元素采用 `ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [deconv2d_with_broadcast_simt_sm80.cu，108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/deconv2d_with_broadcast_simt_sm80.cu#L108-L113)

<a id="binding-9cd4a494f5c14922"></a> `deconv2d_with_broadcast_simt_sm80`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [deconv2d_with_broadcast_simt_sm80.cu，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/deconv2d_with_broadcast_simt_sm80.cu#L53-L57)

<a id="binding-a55d074f0eb6a307"></a> `::Deconv3dSM80TestResidualBlock`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`；D 元素采用 `ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [deconv3d_with_broadcast_simt_sm80.cu，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/deconv3d_with_broadcast_simt_sm80.cu#L107-L112)

<a id="binding-23b4b5cfe1d3caba"></a> `deconv3d_with_broadcast_simt_sm80`。编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)。A 元素采用 `float`；累加元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [deconv3d_with_broadcast_simt_sm80.cu，52 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/deconv3d_with_broadcast_simt_sm80.cu#L52-L56)

[返回SM80 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-dee710a99)
