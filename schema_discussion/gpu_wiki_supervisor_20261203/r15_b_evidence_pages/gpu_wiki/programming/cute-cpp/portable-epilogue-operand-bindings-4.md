# PORTABLE epilogue · 操作数、布局与 tile 的绑定（4）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-77e540fb1768a3e3"></a> `EpilogueBase`。累加元素采用 `typename AccumulatorTile::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base.h，120 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue_base.h#L120)

<a id="binding-46b5590c505d0392"></a> `EpilogueBase`。累加元素采用 `typename AccumulatorTile::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base.h，122 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base.h#L122)

<a id="binding-29fcdf3b31e9560a"></a> `EpilogueBase::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_base.h，142 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base.h#L142-L151)

<a id="binding-cad7e3f3252d3f92"></a> `EpilogueBase::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_base.h，144 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_base.h#L144-L153)

<a id="binding-f516256fc766951a"></a> `EpilogueBase::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_base.h，142 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue_base.h#L142-L151)

<a id="binding-9434f4f3f1570c16"></a> `EpilogueBase::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_base.h，144 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base.h#L144-L153)

<a id="binding-6c6a739628498508"></a> `EpilogueBaseStreamK`。累加元素采用 `typename WarpMmaOperator::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base_streamk.h，75 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L75)

<a id="binding-5fef5b35e4a46e0f"></a> `EpilogueBaseStreamK`。累加元素采用 `typename WarpMmaOperator::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base_streamk.h，75 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L75)

<a id="binding-2719ce4c4406e9e0"></a> `EpilogueDepthwise`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_depthwise.h，74 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L74-L95)

<a id="binding-71e58b1730ef8d32"></a> `EpilogueDepthwise`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_depthwise.h，74 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L74-L95)

<a id="binding-58a2d11a32753d57"></a> `EpilogueDepthwise::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape<ThreadBlockOutputShape::kNHW, ThreadBlockOutputShape::kC>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_depthwise.h，139 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L139-L148)

<a id="binding-aeed5f6b6a119ff1"></a> `EpilogueDepthwise::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape<ThreadBlockOutputShape::kNHW, ThreadBlockOutputShape::kC>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_depthwise.h，139 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L139-L148)

<a id="binding-aa33db03c82f25b2"></a> `EpilogueDirectStore::operator()`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_direct_store.h，75 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L75-L93)

<a id="binding-3d45dc76576310b3"></a> `EpilogueDirectStore::operator()`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_direct_store.h，75 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L75-L93)

<a id="binding-e73caed73ec55e52"></a> `EpilogueGemmKReduction`。warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_gemm_k_reduction.h，79 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L79)

<a id="binding-35ca3a7a517584cf"></a> `EpilogueGemmKReduction`。warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_gemm_k_reduction.h，79 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L79)

<a id="binding-cd87feb5c9580bfe"></a> `EpilogueGemmKReduction`。warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_gemm_k_reduction.h，81 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L81)

<a id="binding-0a9d794770b18dbb"></a> `EpiloguePlanarComplex::SharedStorage::operator()`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_planar_complex.h，148 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L148-L157)

<a id="binding-3214862dde48ded5"></a> `EpiloguePlanarComplex::SharedStorage::operator()`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_planar_complex.h，148 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L148-L157)

<a id="binding-523a1a3be970b1f0"></a> `EpiloguePlanarComplex::operator()`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_planar_complex.h，106 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L106-L131)

<a id="binding-96598befc0411e9b"></a> `EpiloguePlanarComplex::operator()`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_planar_complex.h，106 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L106-L131)

<a id="binding-d2fd380d0af2a2ea"></a> `EpilogueVisitorSoftmax`。输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_visitor_with_softmax.h，77 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L77)

<a id="binding-af135d320b3cc384"></a> `EpilogueVisitorSoftmax`。输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_visitor_with_softmax.h，77 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L77)

<a id="binding-4b1facb57e29af73"></a> `EpilogueWithAbsMax`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，261 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L261-L290)

<a id="binding-a12312439fae0657"></a> `EpilogueWithAbsMax`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，262 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L262-L291)

<a id="binding-7df551a90c904dc9"></a> `EpilogueWithAbsMax`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，261 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L261-L290)

<a id="binding-7e10647ad5cd0f48"></a> `ScalingAndAmaxHelper<Iterator, Fragment, false>`。元素类型采用 `typename Fragment::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，103 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L103)

<a id="binding-d4aadf3d1cb4ba87"></a> `ScalingAndAmaxHelper<Iterator, Fragment, false>`。元素类型采用 `typename Fragment::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，104 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L104)

<a id="binding-e3f4d726bb0354fe"></a> `ScalingAndAmaxHelper<Iterator, Fragment, false>`。元素类型采用 `typename Fragment::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，103 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L103)

<a id="binding-fc6b64ebeebb42be"></a> `ScalingAndAmaxHelper<Iterator, Fragment, true>`。元素类型采用 `typename Fragment::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，126 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L126)

<a id="binding-9bdeaa5879e90a49"></a> `ScalingAndAmaxHelper<Iterator, Fragment, true>`。元素类型采用 `typename Fragment::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，127 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L127)

<a id="binding-22bce6ab5e07c897"></a> `ScalingAndAmaxHelper<Iterator, Fragment, true>`。元素类型采用 `typename Fragment::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_absmax.h，126 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L126)

<a id="binding-57f4391f727fcc96"></a> `EpilogueWithBroadcast`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，260 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L260-L1049)

<a id="binding-facc390283569169"></a> `EpilogueWithBroadcast`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，259 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L259-L1048)

<a id="binding-99326eaee0f993c1"></a> `EpilogueWithBroadcast`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，259 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L259-L1048)

<a id="binding-804e063261a32f67"></a> `EpilogueWithBroadcastOpBase`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，93 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L93)

<a id="binding-b0ab02ea3df28202"></a> `EpilogueWithBroadcastOpBase`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，92 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L92)

<a id="binding-eacd361de06a997d"></a> `EpilogueWithBroadcastOpBase`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，92 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L92)

<a id="binding-cd5d315f828d4304"></a> `EpilogueWithReduction`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_reduction.h，129 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L129-L146)

<a id="binding-0125c3e835fca5be"></a> `EpilogueWithReduction`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_reduction.h，129 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L129-L146)

<a id="binding-eaee7ff4ac10c7a8"></a> `EpilogueWithReduction`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_reduction.h，129 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L129-L146)

<a id="binding-38e41ff30898196e"></a> `EpilogueFusedVisitorConcept`。累加元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor.h，58 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L58-L59)

<a id="binding-063a41c9f8dc5356"></a> `EpilogueFusedVisitorConcept`。累加元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor.h，58 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L58-L59)

<a id="binding-cf2a2a225dcc635e"></a> `EpilogueWithVisitor`。累加元素采用 `typename WarpTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor.h，206 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L206)

<a id="binding-7ab772d7e6773f2e"></a> `EpilogueWithVisitor`。累加元素采用 `typename WarpTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor.h，206 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L206)

<a id="binding-2493c7799762d298"></a> `EpilogueWithVisitorCallbacks`。累加元素采用 `typename WarpTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor_callbacks.h，121 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L121)

<a id="binding-b62fc4ee103296d9"></a> `EpilogueWithVisitorCallbacks`。累加元素采用 `typename WarpTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor_callbacks.h，121 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L121)

<a id="binding-41c5692cc8da4501"></a> `EpilogueWithVisitorCallbacks::OutputOp`。累加元素采用 `ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor_callbacks.h，124 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L124)

<a id="binding-5407615e91b9f6d5"></a> `EpilogueWithVisitorCallbacks::OutputOp`。累加元素采用 `ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor_callbacks.h，124 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L124)

<a id="binding-3148763d7c774afa"></a> `EpilogueWorkspace`。C 元素采用 `typename FragmentC::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_workspace.h，75 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_workspace.h#L75)

<a id="binding-1b96f760f74edb00"></a> `EpilogueWorkspace`。C 元素采用 `typename FragmentC::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_workspace.h，75 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_workspace.h#L75)

<a id="binding-aa183fa490beef75"></a> `OutputTileThreadLayout`。形状采用 `typename Base::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [visitor_2x.hpp，367 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L367)

<a id="binding-8a0233dcead9929a"></a> `OutputTileThreadLayout`。形状采用 `typename Base::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [visitor_2x.hpp，367 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L367)

<a id="binding-f58d99781923c5ab"></a> `TopologicalVisitor2x::Callbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [visitor_2x.hpp，262 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L262)

<a id="binding-d17a10e68fec0478"></a> `TopologicalVisitor2x::Callbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [visitor_2x.hpp，262 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L262)

<a id="binding-2ac65f698cd78d3e"></a> `InterleavedEpilogue`。累加元素采用 `typename AccumulatorTile::Element`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [interleaved_epilogue.h，110 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L110-L113)

<a id="binding-ac9993a9596c627b"></a> `InterleavedEpilogue`。累加元素采用 `typename AccumulatorTile::Element`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [interleaved_epilogue.h，110 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L110-L113)

<a id="binding-022b47bcb0707895"></a> `InterleavedConvPredicatedTileIterator`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1093 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1093)

<a id="binding-8ba7655cde96541c"></a> `InterleavedConvPredicatedTileIterator`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1093 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1093)

<a id="binding-7e982dee202d5191"></a> `InterleavedPredicatedTileIterator`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，819 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L819)

<a id="binding-4709b97a436e2432"></a> `InterleavedPredicatedTileIterator`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，819 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L819)

<a id="binding-721df6059f10ff77"></a> `PredicatedTileIterator`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.h，82 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L82-L92)

<a id="binding-949a7fca1770f13a"></a> `PredicatedTileIterator`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.h，82 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L82-L92)

<a id="binding-ee000c230ea4a9f6"></a> `PredicatedTileIteratorAffineRankN`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename Layout::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_affine.h，81 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L81-L92)

<a id="binding-8ac8546087d2378d"></a> `PredicatedTileIteratorAffineRankN`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename Layout::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_affine.h，81 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L81-L92)

<a id="binding-6467f6cbec0e1b04"></a> `PredicatedTileIteratorAffineLayoutRankNParams`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_affine_layout_params.h，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine_layout_params.h#L54)

<a id="binding-049331a2a55b230f"></a> `PredicatedTileIteratorAffineLayoutRankNParams`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_affine_layout_params.h，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine_layout_params.h#L54)

<a id="binding-7dc686ac1ffb1cd3"></a> `PredicatedTileIteratorBlas3`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_blas3.h，78 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L78-L88)

<a id="binding-73955bb3f64cafff"></a> `PredicatedTileIteratorBlas3`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_blas3.h，78 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L78-L88)

<a id="binding-f3559a79969be5be"></a> `PredicatedTileIteratorConv`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename MappedLayout::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_conv.h，83 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L83-L101)

<a id="binding-22e7f0a9f7c4195f"></a> `PredicatedTileIteratorConv`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename MappedLayout::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_conv.h，83 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L83-L101)

<a id="binding-5d886997b1240e48"></a> `PredicatedTileIteratorDirectConv::set_tile_index`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_direct_conv.h，80 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L80-L92)

<a id="binding-35f9ac4bdf6f2cee"></a> `PredicatedTileIteratorDirectConv::set_tile_index`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_direct_conv.h，80 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L80-L92)

<a id="binding-c370992821ba81e1"></a> `PredicatedTileIteratorPredicates`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_predicates.h，75 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L75-L85)

<a id="binding-68bd6e97ba262700"></a> `PredicatedTileIteratorPredicates`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_predicates.h，75 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L75-L85)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
