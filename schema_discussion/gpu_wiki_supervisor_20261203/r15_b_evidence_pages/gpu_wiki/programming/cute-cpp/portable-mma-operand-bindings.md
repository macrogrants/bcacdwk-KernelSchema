# PORTABLE mma · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-0f1c917d734108fc"></a> `B2bMmaMultistage::copy_tiles_and_advance_0`。目标架构采用 SM80；形状采用 `Shape0`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [b2b_mma_multistage.h，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L147-L186)

<a id="binding-4f244c80ebfe8fe4"></a> `B2bMmaMultistageSmemAccumulator::copy_tiles_and_advance_0`。目标架构采用 SM80；形状采用 `Shape0`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [b2b_mma_multistage_smem_accumulator.h，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L148-L192)

<a id="binding-f157e26dc6046433"></a> `B2bMmaPipelined::operator()`。目标架构采用 `typename Policy0::Operator::ArchTag`；形状采用 `Shape1`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [b2b_mma_pipelined.h，145 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L145-L191)

<a id="binding-1d05f53aa2174492"></a> `B2bMmaPipelinedSmemAccumulator::operator()`。目标架构采用 `typename Policy0::Operator::ArchTag`；形状采用 `Shape1`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [b2b_mma_pipelined_smem_accumulator.h，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L147-L188)

<a id="binding-80932c323027b9c7"></a> `UniversalFMA`。A 输入的寄存器接口采用 1 个 `A`；B 输入的寄存器接口采用 1 个 `B`；C 累加输入的寄存器接口采用 1 个 `C`；D 结果的寄存器接口采用 1 个 `D`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma.hpp，47 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma.hpp#L47-L50)

<a id="binding-1a22cf4ee2340899"></a> `MMA_Atom`。MMA 逻辑 M/N/K采用 `typename Traits::Shape_MNK`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_atom.hpp，62 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L62)

<a id="binding-284e51de5e542b74"></a> `MMA_Traits`。A 的 lane 与值映射采用 `Layout<Shape<_1,_1>>`；B 的 lane 与值映射采用 `Layout<Shape<_1,_1>>`；累加器的 lane 与值映射采用 `Layout<Shape<_1,_1>>`；MMA 逻辑 M/N/K采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_traits.hpp，78 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L78-L90)

<a id="binding-94db54153aafdb0e"></a> `Mma<gemm::GemmShape<1, 1, 1>, 1, ElementA, LayoutA, ElementB, LayoutB, ElementC_, LayoutC, Operator_>`。形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma.h，185 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma.h#L185)

<a id="binding-f6a2721c6b076f46"></a> `ElementwiseInnerProduct< gemm::GemmShape<2, 2, 1>, 1, half_t, half_t, half_t, arch::OpMultiplyAdd>`。C 元素采用 `half_t`；形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_mma.h，108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/thread/depthwise_mma.h#L108-L110)

<a id="binding-0e8ba6cfa8a19e89"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。单条指令形状采用 1×1×1；A 的存储布局采用 行主序；B 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_mma_core_with_lane_access_size.h，550 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L550-L782)

<a id="binding-818b1ad00d1bba8e"></a> `DepthwiseMmaCoreWithLaneAccessSize`。单条指令形状采用 1×1×1；A 的存储布局采用 行主序；B 的存储布局采用 列主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [depthwise_mma_core_with_lane_access_size.h，399 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L399-L403)

<a id="binding-62892bd501ffc1df"></a> `MmaDepthwiseDirectConvSimt`。目标架构采用 SM50；单条指令形状采用 `gemm::GemmShape<1,1,use_dp4a ? 4 : 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_depthwise_simt.h，253 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt.h#L253-L288)

<a id="binding-9ba3a9fc05e258fa"></a> `MmaDepthwiseSimt`。目标架构采用 SM50。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_depthwise_simt.h，124 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt.h#L124)

<a id="binding-16c8258a9015d38a"></a> `DepthwiseDirect2dConvSimtTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_depthwise_simt_tile_iterator.h，362 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L362-L661)

<a id="binding-e910f01bb4b0f149"></a> `DepthwiseMmaSimtTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_depthwise_simt_tile_iterator.h，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L148)

[返回PORTABLE mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
