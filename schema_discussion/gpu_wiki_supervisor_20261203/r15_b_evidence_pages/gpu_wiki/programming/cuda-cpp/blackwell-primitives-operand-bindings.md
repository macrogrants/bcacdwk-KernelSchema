# BLACKWELL primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-2872b0eb3af3daf2"></a> `MlaFwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla_fwd.cu，378 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L378)

<a id="binding-dabf26932997def0"></a> `MlaFwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8。元素类型采用 `float_e4m3_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla_fwd.cu，371 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L371)

<a id="binding-b4d7f1edf54ff864"></a> `MlaFwdRunner`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 FP8，前项的 else 分支。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [77_blackwell_mla_fwd.cu，373 行起](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L373)

<a id="binding-45ed37365a52f532"></a> `Options`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。元素类型采用 `bfloat16_t`；累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [112_blackwell_ssd.cu，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/112_blackwell_ssd.cu#L67-L68)

<a id="binding-d304f3f2ebb5edbb"></a> `TestBed`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。元素类型采用 `typename Option::Element`；累加元素采用 `typename Option::ElementAcc`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [112_blackwell_ssd.cu，349 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/112_blackwell_ssd.cu#L349-L351)

<a id="binding-e673c8a244030589"></a> `::ssd_reference_impl`。元素类型采用 `typename Params::Element`；累加元素采用 `typename Params::ElementAcc`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reference_ssd.hpp，176 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/reference/reference_ssd.hpp#L176-L177)

[返回BLACKWELL primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1c09fb176)
