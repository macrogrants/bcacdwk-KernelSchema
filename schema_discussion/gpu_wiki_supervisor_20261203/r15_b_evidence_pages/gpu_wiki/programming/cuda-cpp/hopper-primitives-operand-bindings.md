# HOPPER primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-26ed2fe96c5c0f8b"></a> `Options`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。元素类型采用 `bfloat16_t`；累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [111_hopper_ssd.cu，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L67-L68)

<a id="binding-3acf9b763863dfc8"></a> `TestBed`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。元素类型采用 `typename Option::Element`；累加元素采用 `typename Option::ElementAcc`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [111_hopper_ssd.cu，348 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L348-L350)

<a id="binding-ceb6ededd0c2d7a3"></a> `::ssd_reference_impl`。元素类型采用 `typename Params::Element`；累加元素采用 `typename Params::ElementAcc`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reference_ssd.hpp，180 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd.hpp#L180-L181)

<a id="binding-caa4b6f44449a5fe"></a> `CumsumKernel`。目标架构采用 SM90；问题形状类型采用 `tuple<int, int, int, int>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reference_ssd_cumsum.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L68-L88)

<a id="binding-10fb71324aa4e38a"></a> `::main`。编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)。A 元素采用 `half_t`；累加元素采用 `float`；B 元素采用 `half_t`；C 元素采用 `half_t`；D 元素采用 `float`；A 的 stride采用 `Stride<RowModeStridesA, RedModeStridesA, BatModeStridesA>`；B 的 stride采用 `Stride<ColModeStridesB, RedModeStridesB, BatModeStridesB>`；C 的 stride采用 `Stride<RowModeStridesC, ColModeStridesC, BatModeStridesC>`；D 的 stride采用 `StrideC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [51_hopper_gett.cu，170 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L170-L185)

<a id="binding-d15208bbeea060a3"></a> `ExampleRunner`。问题形状类型采用 `Shape<int,int,int,int>`；A 的 stride采用 `gemm::TagToStrideA_t<LayoutA>`；B 的 stride采用 `gemm::TagToStrideB_t<LayoutB>`；C 的 stride采用 `gemm::TagToStrideC_t<LayoutC>`；D 的 stride采用 `gemm::TagToStrideC_t<LayoutD>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [52_hopper_gather_scatter_fusion.cu，181 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L181-L186)

[返回HOPPER primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-68531528e)
