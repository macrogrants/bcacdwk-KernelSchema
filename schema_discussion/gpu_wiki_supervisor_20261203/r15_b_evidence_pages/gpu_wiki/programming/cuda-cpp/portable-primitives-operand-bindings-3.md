# PORTABLE primitives · 操作数、布局与 tile 的绑定（3）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-cf0b0dd5b77552f4"></a> `HostTensorPlanarComplex`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [host_tensor_planar_complex.h，84 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L84)

<a id="binding-3d63c41e6ae17802"></a> `HostTensorPlanarComplex`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [host_tensor_planar_complex.h，84 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L84)

<a id="binding-0fa9ff7352040021"></a> `RandomGaussianFunc<complex<Real>>`。元素类型采用 `complex<Real>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_fill.h，202 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L202)

<a id="binding-2ad587e5ffa56566"></a> `RandomGaussianFunc<complex<Real>>`。元素类型采用 `complex<Real>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_fill.h，202 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L202)

<a id="binding-5b43a6b79c3df763"></a> `RandomUniformFunc<complex<Real>>`。元素类型采用 `complex<Real>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_fill.h，561 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L561)

<a id="binding-aae596b5025e62b8"></a> `RandomUniformFunc<complex<Real>>`。元素类型采用 `complex<Real>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_fill.h，667 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L667)

<a id="binding-0e25bcfc4f14efec"></a> `RandomUniformFunc<float_ue8m0_t>`。元素类型采用 `float_ue8m0_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_fill.h，561 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L561)

<a id="binding-0d782becc46259df"></a> `TensorReLuFunc`。张量坐标类型采用 `typename TensorView::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_relu.h，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_relu.h#L66)

<a id="binding-400a3288b749f46d"></a> `::compute_1d_scaling_factor_and_quantized_output`。D 元素采用 `typename ElementTraits<typename EpilogueParams::EngineD::value_type>::type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，373 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L373)

<a id="binding-affe0e69ec47d0bf"></a> `::gett_epilogue`。偏置元素采用 `typename EpilogueParams::VectorBias::value_type`；C 元素采用 `typename EpilogueParams::TensorC::value_type`；计算元素采用 `typename EpilogueParams::ElementCompute`；D 元素采用 `typename EpilogueParams::TensorD::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，622 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L622-L627)

<a id="binding-2f418c1fe4bba92b"></a> `::gett_mainloop`。A 元素采用 `typename ElementTraits<typename MainloopParams::EngineA::value_type>::type`；B 元素采用 `typename ElementTraits<typename MainloopParams::EngineB::value_type>::type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，530 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L530-L531)

<a id="binding-137770125b72dbc5"></a> `GettBlockScalingEpilogueParams`。累加元素采用 `typename Base::ElementAccumulator`；计算元素采用 `typename Base::ElementCompute`；C 的存储布局采用 `typename Base::LayoutC`；D 的存储布局采用 `typename Base::LayoutD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，317 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L317-L333)

<a id="binding-2b1643b8d0caad50"></a> `GettBlockScalingMainloopParams`。累加元素采用 `typename Base::ElementAccumulator`；A 的存储布局采用 `typename Base::LayoutA`；B 的存储布局采用 `typename Base::LayoutB`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，134 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L134-L140)

<a id="binding-fe031a61d7dc9198"></a> `GettEpilogueParams`。C 的存储布局采用 `typename TensorC::layout_type`；D 的存储布局采用 `typename TensorD::layout_type`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，210 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L210-L212)

<a id="binding-a79351742dfff5ba"></a> `GettMainloopParams`。A 的存储布局采用 `typename TensorA::layout_type`；B 的存储布局采用 `typename TensorB::layout_type`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，83 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L83-L85)

<a id="binding-9fad3dadafec7d4c"></a> `RandomUniformFunc<float_ue8m0_t>`。元素类型采用 `float_ue8m0_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_fill.h，665 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L665)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1a18788cd)
