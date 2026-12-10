# SM70 conv · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-a92e2b3b077ca73f"></a> `::Conv2dFpropSM70TestResidualBlock`。编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `ElementAccumulator`；D 元素采用 `ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv2d_fprop_with_broadcast_sm70.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm70.cu#L64-L68)

[返回SM70 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-94e9adf3e)
