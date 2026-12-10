# SM75 conv · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-1953c77fe5770eb8"></a> `::run_fused_conv2d_fprop_optimized_f16_sm75_rf_res`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_rf.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L147-L163)

<a id="binding-d5a461de0199b190"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm75`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_rf.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L64-L79)

<a id="binding-a82dcf2288fb8957"></a> `::run_fused_conv2d_fprop_optimized_f16_sm75_shmem`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_shmem.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L147-L163)

<a id="binding-a4d1c9ac633c461d"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm75`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm75_shmem.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L64-L79)

<a id="binding-08fe9adcb07ff943"></a> `::run_fused_conv2d_fprop_optimized_s8_sm75_rf_res`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_rf.cu，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L148-L164)

<a id="binding-0be4dd12d5a67857"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm75`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_rf.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L64-L79)

<a id="binding-dcf086c396ade2dd"></a> `::run_fused_conv2d_fprop_optimized_s8_sm75_shmem`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_shmem.cu，146 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L146-L162)

<a id="binding-221c0ce427338c19"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm75`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 8×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm75_shmem.cu，63 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L63-L78)

<a id="binding-c0e586c0bf3f1507"></a> `::Conv2dFpropSM75TestResidualBlock`。编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `ElementAccumulator`；D 元素采用 `ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_with_broadcast_sm75.cu，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L107-L111)

<a id="binding-afd001061e6528e6"></a> `conv2d_fprop_with_broadcast_sm75`。编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_with_broadcast_sm75.cu，52 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L52-L56)

<a id="binding-bb944db0a4dea185"></a> `conv2d_fprop_with_reduction_sm75`。编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；epilogue 的输出运算采用 `epilogue::thread::LinearCombinationWithElementwise< float, float, half_t, half_t, 8 >`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_with_reduction_sm75.cu，51 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_reduction_sm75.cu#L51-L57)

[返回SM75 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-165a204da)
