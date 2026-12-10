# SM90 epilogue · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-249120f42cea591e"></a> `AuxLoadDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，411 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L411-L412)

<a id="binding-44ed015f68b81a0d"></a> `AuxLoadDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，353 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L353-L354)

<a id="binding-72a4bf04ef530682"></a> `AuxStoreDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，432 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L432-L433)

<a id="binding-a0a0c515e25b0c5a"></a> `AuxStoreDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，374 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L374-L375)

<a id="binding-855d476d0e0a6328"></a> `CollectiveBuilder`。C 元素采用 `conditional_t<is_void_v<ElementC_>, ElementD, ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOperation>, ElementD_>`；epilogue 调度采用 `NoSmemWarpSpecialized`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，487 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L487-L863)

<a id="binding-5f3321d3256e1788"></a> `CollectiveBuilder`。C 元素采用 `conditional_t<is_void_v<ElementC_>, ElementD, ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOperation>, ElementD_>`；epilogue 调度采用 `NoSmemWarpSpecialized`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，440 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L440-L786)

<a id="binding-e5da1846a5c799c3"></a> `EpilogueDescriptor`。epilogue tile采用 `decltype( detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK >() )`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，386 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L386)

<a id="binding-ce6d715de6053f34"></a> `EpilogueDescriptor`。epilogue tile采用 `decltype( detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK >() )`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，328 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L328)

<a id="binding-a5c749d191407334"></a> `RowBroadcastDescriptor`。元素类型采用 `ElementVector`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，397 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L397)

<a id="binding-addddd34e3b6a911"></a> `Sm90TmaBuilderImpl`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOpOrCallbacks>, ElementD_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，300 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L300-L304)

<a id="binding-3b162d25f1cceb8a"></a> `Sm90TmaBuilderImpl`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOpOrCallbacks>, ElementD_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，265 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L265-L269)

<a id="binding-aebc2bc1b665ed4d"></a> `UnusedFusionOp`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，779 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L779)

<a id="binding-9519b1d4697c9240"></a> `UnusedFusionOp`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，724 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L724)

<a id="binding-ab181da1d5fe9d72"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_array_tma_warpspecialized.hpp，642 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L642-L644)

<a id="binding-7239996d751bb600"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized.hpp，495 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L495-L497)

<a id="binding-bed26e1b49834544"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized.hpp，549 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L549-L551)

<a id="binding-a04f9096f71cd0b1"></a> `Sm90EpilogueTmaWarpSpecializedBiasElementwise`。偏置元素采用 `typename Impl::ThreadEpilogueOp::ElementBias`；计算元素采用 `typename Impl::ThreadEpilogueOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp，103 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp#L103-L104)

<a id="binding-52319c2832877286"></a> `ProducerLoadArgs::Sm90TopologicalVisitor::ConsumerStoreCallbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_visitor_tma_warpspecialized.hpp，709 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L709)

<a id="binding-4957a7851dcb9019"></a> `ProducerLoadArgs::Sm90TopologicalVisitor::ConsumerStoreCallbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_visitor_tma_warpspecialized.hpp，655 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L655)

<a id="binding-9b627f9f372fff6c"></a> `Arguments`。D 的 stride采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_visitor_allreduce_tma_warpspecialized.hpp，349 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L349)

<a id="binding-b4e32342beb9f589"></a> `SsdEpilogue`。D 元素采用 `Element_`；D 的存储布局采用 `conditional_t< D_HAS_HDIM, LayoutD_2D, LayoutD_1D >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm90_ssd_epilogue.hpp，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L64-L126)

<a id="binding-8661269dfce2bf2c"></a> `AuxLoadDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，357 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L357-L358)

<a id="binding-0dfc44d4b53cf01b"></a> `AuxLoadDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，411 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L411-L412)

<a id="binding-42172a7942582c6e"></a> `AuxLoadDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，411 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L411-L412)

<a id="binding-88885f882d7aaf5c"></a> `AuxStoreDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，378 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L378-L379)

<a id="binding-a1272944472bb2c4"></a> `AuxStoreDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，432 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L432-L433)

<a id="binding-29416c0d4b838b6c"></a> `AuxStoreDescriptor`。元素类型采用 `ElementAux`；epilogue tile采用 `typename EpilogueDescriptor::EpilogueTile`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，432 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L432-L433)

<a id="binding-d256acd6708a7525"></a> `CollectiveBuilder`。C 元素采用 `conditional_t<is_void_v<ElementC_>, ElementD, ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOperation>, ElementD_>`；epilogue 调度采用 `NoSmemWarpSpecialized`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，433 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L433-L796)

<a id="binding-20379fde561df12a"></a> `CollectiveBuilder`。C 元素采用 `conditional_t<is_void_v<ElementC_>, ElementD, ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOperation>, ElementD_>`；epilogue 调度采用 `NoSmemWarpSpecialized`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，487 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L487-L863)

<a id="binding-481891e08537043f"></a> `CollectiveBuilder`。C 元素采用 `conditional_t<is_void_v<ElementC_>, ElementD, ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOperation>, ElementD_>`；epilogue 调度采用 `NoSmemWarpSpecialized`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，487 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L487-L863)

<a id="binding-a4c2a178ab54cee8"></a> `EpilogueDescriptor`。epilogue tile采用 `decltype( detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK >() )`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，332 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L332)

<a id="binding-e7c87617626d66ad"></a> `EpilogueDescriptor`。epilogue tile采用 `decltype( detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK >() )`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，386 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L386)

<a id="binding-263ef68e75236e4b"></a> `EpilogueDescriptor`。epilogue tile采用 `decltype( detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK >() )`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，386 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L386)

<a id="binding-59a35840318982c8"></a> `Sm90TmaBuilderImpl`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOpOrCallbacks>, ElementD_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，256 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L256-L260)

<a id="binding-565e0f6c04397bf5"></a> `Sm90TmaBuilderImpl`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOpOrCallbacks>, ElementD_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，300 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L300-L304)

<a id="binding-5627d9fa1e6ad751"></a> `Sm90TmaBuilderImpl`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`；D 元素采用 `conditional_t<is_void_v<ElementD_>, fusion::get_element_aux_t<FusionOpOrCallbacks>, ElementD_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，300 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L300-L304)

<a id="binding-992b4e974fb32252"></a> `UnusedFusionOp`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，725 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L725)

<a id="binding-59db5e4fd5cb2304"></a> `UnusedFusionOp`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，779 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L779)

<a id="binding-e90c7e614a3f6215"></a> `UnusedFusionOp`。C 元素采用 `conditional_t<is_void_v<ElementC_>,ElementD,ElementC_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_builder.inl，779 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L779)

<a id="binding-fd8cab8f56cbaa76"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_array_tma_warpspecialized.hpp，678 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L678-L680)

<a id="binding-ca345da22f276a0d"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_array_tma_warpspecialized.hpp，642 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L642-L644)

<a id="binding-49e170e475ec5fde"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_array_tma_warpspecialized.hpp，649 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L649-L651)

<a id="binding-0d911d5c3b5a7146"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized.hpp，549 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L549-L551)

<a id="binding-9e97a17ed0ac7104"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized.hpp，549 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L549-L551)

<a id="binding-e30842eaebd8c720"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized.hpp，549 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L549-L551)

<a id="binding-b5f6d8b1fff74bc4"></a> `::store`。累加元素采用 `typename AccEngine::value_type`；计算元素采用 `conditional_t<is_void_v<ElementCompute_>,ElementAccumulator,ElementCompute_>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized.hpp，548 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L548-L550)

<a id="binding-74fa7cd4cc0887b2"></a> `Sm90EpilogueTmaWarpSpecializedBiasElementwise`。偏置元素采用 `typename Impl::ThreadEpilogueOp::ElementBias`；计算元素采用 `typename Impl::ThreadEpilogueOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp，109 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp#L109-L110)

<a id="binding-7510ba3d23055f89"></a> `Sm90EpilogueTmaWarpSpecializedBiasElementwise`。偏置元素采用 `typename Impl::ThreadEpilogueOp::ElementBias`；计算元素采用 `typename Impl::ThreadEpilogueOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp，109 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp#L109-L110)

<a id="binding-d4062bde99dab8c3"></a> `ProducerLoadArgs::Sm90TopologicalVisitor::ConsumerStoreCallbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_visitor_tma_warpspecialized.hpp，709 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L709)

<a id="binding-febf76b2dd33bd57"></a> `ProducerLoadArgs::Sm90TopologicalVisitor::ConsumerStoreCallbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_visitor_tma_warpspecialized.hpp，708 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L708)

<a id="binding-c194ecf21ddec9ff"></a> `ProducerLoadArgs::Sm90TopologicalVisitor::ConsumerStoreCallbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm90_visitor_tma_warpspecialized.hpp，847 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L847)

[返回SM90 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
