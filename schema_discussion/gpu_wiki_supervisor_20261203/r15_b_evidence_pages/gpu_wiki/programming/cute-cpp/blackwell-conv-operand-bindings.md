# BLACKWELL conv · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-848d751fc961aaa5"></a> `76_blackwell_conv_dgrad`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。目标架构采用 SM100；cluster 形状采用 1×1×1；累加元素采用 `float`；激活元素采用 `half_t`；计算元素采用 `float`；滤波器元素采用 `half_t`；A 的存储布局采用 `layout::TensorNDHWC`；B 的存储布局采用 `layout::TensorNDHWC`；C 的存储布局采用 `layout::TensorNDHWC`；问题形状类型采用 `conv::ConvProblemShape<ConvOp, CollectiveMainloop::DispatchPolicy::NumSpatialDimensions>`；C 的 stride采用 `typename Conv::ConvKernel::StrideC`；D 的 stride采用 `typename Conv::ConvKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [76_blackwell_conv_dgrad.cu，92 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L92-L152)

<a id="binding-3ea371c8b4e998a9"></a> `76_blackwell_conv_fprop`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。目标架构采用 SM100；cluster 形状采用 1×1×1；累加元素采用 `float`；激活元素采用 `half_t`；计算元素采用 `float`；滤波器元素采用 `half_t`；A 的存储布局采用 `layout::TensorNDHWC`；B 的存储布局采用 `layout::TensorNDHWC`；C 的存储布局采用 `layout::TensorNDHWC`；问题形状类型采用 `conv::ConvProblemShape<ConvOp, CollectiveMainloop::DispatchPolicy::NumSpatialDimensions>`；C 的 stride采用 `typename Conv::ConvKernel::StrideC`；D 的 stride采用 `typename Conv::ConvKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [76_blackwell_conv_fprop.cu，92 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L92-L152)

<a id="binding-6e719c559eab0c8b"></a> `76_blackwell_conv_wgrad`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。目标架构采用 SM100；cluster 形状采用 1×1×1；累加元素采用 `float`；激活元素采用 `half_t`；计算元素采用 `float`；滤波器元素采用 `half_t`；A 的存储布局采用 `layout::TensorNDHWC`；B 的存储布局采用 `layout::TensorNDHWC`；C 的存储布局采用 `layout::TensorKCSRT`；问题形状类型采用 `conv::ConvProblemShape<ConvOp, CollectiveMainloop::DispatchPolicy::NumSpatialDimensions>`；C 的 stride采用 `typename Conv::ConvKernel::StrideC`；D 的 stride采用 `typename Conv::ConvKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [76_blackwell_conv_wgrad.cu，92 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L92-L152)

[返回BLACKWELL conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1c09fb176)
