# BLACKWELL collective · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-65c4bb64cfde3ab1"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；D 元素采用 `half_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；D 的存储布局采用 列主序；A 的 stride采用 `typename Gemm::GemmKernel::StrideA`；B 的 stride采用 `typename Gemm::GemmKernel::StrideB`；C 的 stride采用 `typename Gemm::GemmKernel::StrideC`；D 的 stride采用 `typename Gemm::GemmKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [71_blackwell_gemm_with_collective_builder.cu，168 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L168-L253)

<a id="binding-941182ae53e8e998"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；D 元素采用 `half_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；D 的存储布局采用 列主序；A 的 stride采用 `typename Gemm::GemmKernel::StrideA`；B 的 stride采用 `typename Gemm::GemmKernel::StrideB`；C 的 stride采用 `typename Gemm::GemmKernel::StrideC`；D 的 stride采用 `typename Gemm::GemmKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [71_blackwell_gemm_with_collective_builder.cu，172 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L172-L257)

<a id="binding-a5ddca563a480b1a"></a> `ExampleRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `float`；D 元素采用 `half_t`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 列主序；D 的存储布局采用 列主序；A 的 stride采用 `typename Gemm::GemmKernel::StrideA`；B 的 stride采用 `typename Gemm::GemmKernel::StrideB`；C 的 stride采用 `typename Gemm::GemmKernel::StrideC`；D 的 stride采用 `typename Gemm::GemmKernel::StrideD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [71_blackwell_gemm_with_collective_builder.cu，172 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L172-L257)

[返回BLACKWELL collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1c09fb176)
