# PORTABLE collective · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-a8ea5ad785ccaa74"></a> `::check_input_datatypes`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，494 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L494-L495)

<a id="binding-8258fb25fc43ff64"></a> `::select_instr`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`；scale 元素采用 `ElementSFA`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，733 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L733-L738)

<a id="binding-1e913e0b658a700f"></a> `::tag_to_umma_major_A`。A 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，96 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L96)

<a id="binding-9d6df2f1a0b6e76c"></a> `::tag_to_umma_major_B`。B 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，118 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L118)

<a id="binding-d2b488782043d059"></a> `::check_input_datatypes`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，494 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L494-L495)

<a id="binding-7ebf5546af67bc7c"></a> `::check_input_datatypes`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，494 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L494-L495)

<a id="binding-9c7f8637a61f1735"></a> `::check_input_datatypes`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，494 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L494-L495)

<a id="binding-9cf601bfd849d084"></a> `::select_instr`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`；scale 元素采用 `ElementSFA`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，733 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L733-L738)

<a id="binding-55bce7322960f437"></a> `::select_instr`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`；scale 元素采用 `ElementSFA`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，733 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L733-L738)

<a id="binding-b880fd6b352ecc01"></a> `::select_instr`。A 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::data_type`；B 元素采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::data_type`；scale 元素采用 `ElementSFA`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [sm1xx_common.inl，734 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L734-L739)

<a id="binding-d51d24333ec7ea30"></a> `::tag_to_umma_major_A`。A 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，96 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L96)

<a id="binding-401a6d74f4d899fd"></a> `::tag_to_umma_major_A`。A 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，96 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L96)

<a id="binding-34f68f9629099712"></a> `::tag_to_umma_major_A`。A 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，96 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L96)

<a id="binding-fa110597bfdfd083"></a> `::tag_to_umma_major_B`。B 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，118 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L118)

<a id="binding-bddb10d9a2563c05"></a> `::tag_to_umma_major_B`。B 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，118 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L118)

<a id="binding-e76082e0938fec3d"></a> `::tag_to_umma_major_B`。B 的存储布局采用 `remove_pointer_t<Layout>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm1xx_common.inl，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L118)

<a id="binding-bae55468a3b170bd"></a> `GmmaFP8Accumulation`。累加元素采用 `typename EngineAccum::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fp8_accumulation.hpp，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L53)

<a id="binding-e3267d3655243240"></a> `GmmaFP8Accumulation`。累加元素采用 `typename EngineAccum::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fp8_accumulation.hpp，53 行起](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L53)

<a id="binding-f477209f1f6da32d"></a> `GmmaFP8Accumulation::operator()`。累加元素采用 `typename EngineAccum::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [fp8_accumulation.hpp，53 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L53)

[返回PORTABLE collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
