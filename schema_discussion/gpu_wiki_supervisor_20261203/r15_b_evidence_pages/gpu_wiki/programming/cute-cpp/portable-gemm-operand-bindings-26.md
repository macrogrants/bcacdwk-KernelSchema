# PORTABLE gemm · 操作数、布局与 tile 的绑定（26）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-acca615d5ad48a76"></a> `ConvReferenceImpl`。累加元素采用 `platform::conditional_t<platform::is_same_v<typename EpilogueFusionParams::ElementAcc, double>, double, float>`；偏置元素采用 `typename EpilogueFusionParams::TensorBias::value_type`；C 元素采用 `typename EpilogueFusionParams::ElementC`；计算元素采用 `typename EpilogueFusionParams::ElementCompute`；输出元素采用 `typename EpilogueFusionParams::ElementOut`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conv.hpp，138 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/conv.hpp#L138-L143)

<a id="binding-aa452c19e381106d"></a> `::compute_1d_scaling_factor_and_quantized_output`。D 元素采用 `typename ElementTraits<typename EpilogueParams::EngineD::value_type>::type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，373 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L373)

<a id="binding-cfffdbb686b15665"></a> `::compute_1d_scaling_factor_and_quantized_output`。D 元素采用 `typename ElementTraits<typename EpilogueParams::EngineD::value_type>::type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，373 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L373)

<a id="binding-050a3ea03028af53"></a> `::gett_epilogue`。偏置元素采用 `typename EpilogueParams::VectorBias::value_type`；C 元素采用 `typename EpilogueParams::TensorC::value_type`；计算元素采用 `typename EpilogueParams::ElementCompute`；D 元素采用 `typename EpilogueParams::TensorD::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，622 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L622-L627)

<a id="binding-96e87c6dcc992fe7"></a> `::gett_epilogue`。偏置元素采用 `typename EpilogueParams::VectorBias::value_type`；C 元素采用 `typename EpilogueParams::TensorC::value_type`；计算元素采用 `typename EpilogueParams::ElementCompute`；D 元素采用 `typename EpilogueParams::TensorD::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，622 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L622-L627)

<a id="binding-3219a2baf0a72892"></a> `::gett_mainloop`。A 元素采用 `typename ElementTraits<typename MainloopParams::EngineA::value_type>::type`；B 元素采用 `typename ElementTraits<typename MainloopParams::EngineB::value_type>::type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，530 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L530-L531)

<a id="binding-11f8cae15847b925"></a> `::gett_mainloop`。A 元素采用 `typename ElementTraits<typename MainloopParams::EngineA::value_type>::type`；B 元素采用 `typename ElementTraits<typename MainloopParams::EngineB::value_type>::type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [gett.hpp，530 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L530-L531)

<a id="binding-dcc562e50eb320c4"></a> `GettBlockScalingEpilogueParams`。累加元素采用 `typename Base::ElementAccumulator`；计算元素采用 `typename Base::ElementCompute`；C 的存储布局采用 `typename Base::LayoutC`；D 的存储布局采用 `typename Base::LayoutD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，317 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L317-L333)

<a id="binding-4f953a722ac83acc"></a> `GettBlockScalingEpilogueParams`。累加元素采用 `typename Base::ElementAccumulator`；计算元素采用 `typename Base::ElementCompute`；C 的存储布局采用 `typename Base::LayoutC`；D 的存储布局采用 `typename Base::LayoutD`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，317 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L317-L333)

<a id="binding-da350576b7f7bc07"></a> `GettBlockScalingMainloopParams`。累加元素采用 `typename Base::ElementAccumulator`；A 的存储布局采用 `typename Base::LayoutA`；B 的存储布局采用 `typename Base::LayoutB`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，134 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L134-L140)

<a id="binding-13bf02d47dfc5458"></a> `GettBlockScalingMainloopParams`。累加元素采用 `typename Base::ElementAccumulator`；A 的存储布局采用 `typename Base::LayoutA`；B 的存储布局采用 `typename Base::LayoutB`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，134 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L134-L140)

<a id="binding-82fccd60f6e30a08"></a> `GettEpilogueParams`。C 的存储布局采用 `typename TensorC::layout_type`；D 的存储布局采用 `typename TensorD::layout_type`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，210 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L210-L212)

<a id="binding-3b77255dcc3dbd92"></a> `GettEpilogueParams`。C 的存储布局采用 `typename TensorC::layout_type`；D 的存储布局采用 `typename TensorD::layout_type`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，210 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L210-L212)

<a id="binding-842ab1a6d0e424f8"></a> `GettMainloopParams`。A 的存储布局采用 `typename TensorA::layout_type`；B 的存储布局采用 `typename TensorB::layout_type`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，83 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L83-L85)

<a id="binding-9934cee20bdafa92"></a> `GettMainloopParams`。A 的存储布局采用 `typename TensorA::layout_type`；B 的存储布局采用 `typename TensorB::layout_type`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gett.hpp，83 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L83-L85)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
