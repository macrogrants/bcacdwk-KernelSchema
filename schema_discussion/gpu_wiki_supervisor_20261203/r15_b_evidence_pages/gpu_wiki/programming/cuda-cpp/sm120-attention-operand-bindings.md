# SM120 attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-094bb1448cd3a905"></a> `::run_flash_fwd`。cluster 形状采用 `typename Kernel_traits::ClusterShape_MNK`；元素类型采用 `typename Kernel_traits::Element`；输出元素采用 `typename Kernel_traits::ElementOut`；scale 元素采用 `typename Kernel_traits::ElementSF`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [launcher.h，39 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L39-L44)

<a id="binding-956f6e457339db59"></a> `MMA_Traits`。下列对应各自行号的局部作用域。A 的 lane 与值映射采用 `Layout<Shape<Shape<_4, _8>, Shape<_8, _2, _2>>, Stride<Stride<_128, _1>, Stride<_16, _8, _512>>>`（源 356 行）；B 的 lane 与值映射采用 `Layout<Shape<Shape<_4, _8>, Shape<_8, _2, _4>>, Stride<Stride<_256, _1>, Stride<_32, _1024, _8>>>`（源 359 行）；B 的 lane 与值映射采用 `Layout<Shape<Shape<_4, _8>, Shape<_8, _2, _8>>, Stride<Stride<_512, _1>, Stride<_64, _2048, _8>>>`（源 385 行）；累加器的 lane 与值映射采用 `Layout<Shape<Shape<_4, _8>, Shape<Shape<_2, _4>, _2>>, Stride<Stride<_32, _1>, Stride<Stride<_16, _128>, _8>>>`（源 366 行）；累加器的 lane 与值映射采用 `Layout<Shape<Shape<_4, _8>, Shape<Shape<_2, _8>, _2>>, Stride<Stride<_32, _1>, Stride<Stride<_16, _128>, _8>>>`（源 392 行）；MMA 逻辑 M/N/K采用 16×32×64（源 353 行）；MMA 逻辑 M/N/K采用 16×64×64（源 379 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [cute_extension.h，353 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L353-L392)

<a id="binding-de0dc7125d5f4760"></a> `SM120_16x32x64_TN_VS_NVFP4`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 8 个 `uint32_t`；C 累加输入的寄存器接口采用 16 个 `float`；D 结果的寄存器接口采用 16 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [cute_extension.h，89 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L89-L92)

<a id="binding-3c0058c282759d2a"></a> `SM120_16x64x64_TN_VS_NVFP4`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 16 个 `uint32_t`；C 累加输入的寄存器接口采用 32 个 `float`；D 结果的寄存器接口采用 32 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [cute_extension.h，225 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L225-L228)

<a id="binding-249744bd6358c43b"></a> `CollectiveMainloopFwd`。cluster 形状采用 `typename Ktraits::ClusterShape_MNK`；元素类型采用 `typename Ktraits::Element`；scale 元素采用 `typename Ktraits::ElementSF`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mainloop.cuh，39 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L39-L44)

<a id="binding-a821dc7a36f28be0"></a> `KLoader`。元素类型采用 `typename Traits::Element`；scale 元素采用 `typename Traits::ElementSF`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [load_k.cuh，38 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L38-L39)

<a id="binding-e3e2fa7ab170651f"></a> `QLoader`。元素类型采用 `typename Traits::Element`；scale 元素采用 `typename Traits::ElementSF`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [load_q.cuh，38 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L38-L39)

<a id="binding-4cb88043c60f5577"></a> `VLoader`。元素类型采用 `typename Traits::Element`；scale 元素采用 `typename Traits::ElementSF`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [load_v.cuh，38 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L38-L39)

<a id="binding-0b706f2289278d76"></a> `::attention_kernel_ws`。cluster 形状采用 `typename Ktraits::ClusterShape_MNK`；元素类型采用 `typename Ktraits::Element`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [attention_kernel.h，63 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L63-L67)

<a id="binding-2cfae0e5448e1796"></a> `Flash_fwd_kernel_traits`。cluster 的 M/N/K采用 1×1×1；元素类型采用 `float_e2m1_t`；scale 元素采用 `float_ue4m3_t`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [traits.h，94 行起](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L94-L102)

[返回SM120 attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-d01936de9)
