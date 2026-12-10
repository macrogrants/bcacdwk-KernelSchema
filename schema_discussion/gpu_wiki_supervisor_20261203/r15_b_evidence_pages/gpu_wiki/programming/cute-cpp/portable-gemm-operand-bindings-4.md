# PORTABLE gemm · 操作数、布局与 tile 的绑定（4）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-68f97ded8e1d1e56"></a> `MmaTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op.h，200 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L200-L206)

<a id="binding-d46b5b724e8ffe61"></a> `MmaTensorOpFastF32`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op_fast_f32.h，209 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L209-L242)

<a id="binding-f5c2dccc9bc6a127"></a> `MmaTensorOpMultiplicandTileAccessIterator::else`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_access_iterator.h，127 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L127)

<a id="binding-76d0b9a494c1cb5e"></a> `::add_pointer_offset`。元素类型采用 `int8_t`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，1381 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1381-L3607)

<a id="binding-dde35049501d680b"></a> `::operator--`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，551 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L551)

<a id="binding-421dcf05a1b360be"></a> `MmaTensorOpAccumulatorTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3315 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3315)

<a id="binding-c7863cb29738c199"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，2710 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2710)

<a id="binding-b4d83c4d29fbf270"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，2409 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2409)

<a id="binding-e912706cafc91192"></a> `MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3011 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3011)

<a id="binding-2b4ef5211b78c6f6"></a> `MmaTensorOpMultiplicandTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，153 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L153-L2171)

<a id="binding-b55f3da182c2d4f2"></a> `SparseMmaTensorOpMetaTileIterator::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_sparse.h，116 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L116)

<a id="binding-f1ccacd450aaf18b"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，646 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L646)

<a id="binding-06769a2a0654b034"></a> `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，143 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L143)

<a id="binding-4baa2234ad2cfec0"></a> `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，391 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L391)

<a id="binding-5d163d9cde1450f0"></a> `MmaTensorOpWmma`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。目标架构采用 `typename Policy::Operator::ArchTag`；单条指令形状采用 `typename Policy::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op_wmma.h，116 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L116-L125)

<a id="binding-46aed225e3ca1e7a"></a> `MmaWithReductionTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_with_reduction_tensor_op.h，127 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L127-L133)

<a id="binding-1df930539cdaf959"></a> `ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, Policy_, 32, PartitionsK_>::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [scale_bias_tile_iterator.h，136 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L136)

<a id="binding-0208fdf40c766b43"></a> `ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, Policy_, 32, PartitionsK_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [scale_bias_tile_iterator.h，397 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L397)

<a id="binding-1d4be8bdf1d6a4ea"></a> `TileIteratorPlanarComplex`。元素类型采用 `typename TileIterator::Element`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tile_iterator_planar_complex.h，61 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/tile_iterator_planar_complex.h#L61-L76)

<a id="binding-fd29e7866083d1f5"></a> `AffineRank2ColumnMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，755 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L755)

<a id="binding-cc72b787ee79a28f"></a> `AffineRank2RowMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，863 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L863)

<a id="binding-3cfc377be658cc64"></a> `AffineRankN`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，615 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L615)

<a id="binding-56b86b8de70cd113"></a> `ColumnMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，175 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L175)

<a id="binding-cd5912731dec7ef1"></a> `ColumnMajorBlockLinear`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1018 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L1018)

<a id="binding-ae6f39dfa752736b"></a> `ColumnMajorInterleaved`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，376 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L376)

<a id="binding-438cb83267dd9d44"></a> `ContiguousMatrix`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，488 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L488)

<a id="binding-028a57286e9a9ae7"></a> `GeneralMatrix`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1217 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L1217)

<a id="binding-0ee86984f1e156d0"></a> `RowMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，83 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L83)

<a id="binding-d6f6f58478051e53"></a> `RowMajorBlockLinear`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1118 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L1118)

<a id="binding-9aa6fb80c0045b8c"></a> `RowMajorInterleaved`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，270 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L270)

<a id="binding-ab63088591b05e1c"></a> `PitchLinear`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear.h，76 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/pitch_linear.h#L76)

<a id="binding-dd1e93dbfd7d8f14"></a> `TensorCxRSKx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，420 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L420)

<a id="binding-935ec33569ccd661"></a> `TensorNCHW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，226 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L226)

<a id="binding-81d6b90a52d8770a"></a> `TensorNCxHWx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，311 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L311)

<a id="binding-cbba247fd4bb1777"></a> `TensorNDHWC`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，533 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L533)

<a id="binding-b2d7ea8f8ff655a5"></a> `TensorNHWC`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，79 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor.h#L79)

<a id="binding-f630f76bc8a47151"></a> `PackedVectorLayout`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [vector.h，58 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/vector.h#L58)

<a id="binding-d2a20257cf204f41"></a> `Quaternion`。元素类型采用 `typename Base::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [quaternion.h，67 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/quaternion.h#L67)

<a id="binding-5d4294eab8067ca1"></a> `ReduceSplitK`。累加元素采用 `typename ReductionKernel::ElementAccumulator`；输出元素采用 `typename ReductionKernel::ElementOutput`；形状采用 `typename ReductionKernel::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_split_k.h，54 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/reduce_split_k.h#L54-L60)

<a id="binding-fad681e33eb5cad2"></a> `TensorReduction`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce.h，73 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce.h#L73)

<a id="binding-3f016b00fe0673e6"></a> `ReduceSplitK`。累加元素采用 `typename ReductionOp::ElementAccumulator`；输出元素采用 `typename OutputOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduce_split_k.h，71 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_split_k.h#L71-L72)

<a id="binding-d5abfc3aaa9a671a"></a> `IdentityTensorLayout`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref.h，66 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref.h#L66)

<a id="binding-4b0d9ec368e29602"></a> `TensorRef`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref.h，177 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref.h#L177)

<a id="binding-134569736c51fa4f"></a> `TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef<Element, Layout> ref_imag`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref_planar_complex.h，129 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L129)

<a id="binding-02fc4159408ec832"></a> `TensorView`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_view.h，93 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view.h#L93)

<a id="binding-296e9487c3507472"></a> `TensorViewPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorView<Element, Layout> view_imag`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_view_planar_complex.h，93 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view_planar_complex.h#L93)

<a id="binding-f3008973afc476c5"></a> `Matrix`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，89 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/thread/matrix.h#L89)

<a id="binding-bfae087934c185d4"></a> `PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，791 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L791)

<a id="binding-665167aa4c076565"></a> `PitchLinearStridedWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，365 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L365)

<a id="binding-137832f8f86a1da1"></a> `PitchLinearStripminedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，72 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L72)

<a id="binding-d7db1e2899ad9c56"></a> `PitchLinearTilePolicyStripminedThreadContiguous`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，159 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L159)

<a id="binding-373a6b2029b692d5"></a> `PitchLinearTilePolicyStripminedThreadStrided`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，187 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L187)

<a id="binding-1c702ea49f04c99a"></a> `PitchLinearWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，224 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L224)

<a id="binding-a5297e03afde723a"></a> `PitchLinearWarpStripedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，652 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L652)

<a id="binding-e14b7ec60a613385"></a> `TransposePitchLinearThreadMap`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，490 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L490-L493)

<a id="binding-3d325ddb12815ca2"></a> `TransposePitchLinearThreadMap2DThreadTile`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，877 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L877-L880)

<a id="binding-1531e515d94ab7c0"></a> `TransposePitchLinearThreadMapSimt`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，591 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L591-L594)

<a id="binding-aa439d304a104b48"></a> `Transpose<ElementCount_, layout::PitchLinearShape<4,4> , int8_t>`。元素类型采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [transpose.h，55 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/thread/transpose.h#L55)

<a id="binding-45ba046849db3058"></a> `EllPredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，987 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L987-L1182)

<a id="binding-c6697817b8584a24"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，599 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L599)

<a id="binding-d02ddbf46a651544"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE EllPredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，89 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L89)

<a id="binding-ce2f142c6def75b0"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，791 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L791)

<a id="binding-27eda2abf07118bc"></a> `EllPredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，951 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L951)

<a id="binding-886efa761723b3fd"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，495 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L495)

<a id="binding-634198d90af32f15"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，168 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L168)

<a id="binding-6f970ebae15ef55a"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，723 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L723)

<a id="binding-cd03b71ac6c9cfd9"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，1153 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1153)

<a id="binding-321d44e302d9bb3e"></a> `PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_access_iterator.h，91 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L91)

<a id="binding-fe8a34699276db2f"></a> `PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_access_iterator.h，265 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L265)

<a id="binding-22123cc306b7eae3"></a> `PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_iterator.h，90 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L90)

<a id="binding-397ced694ed779fc"></a> `PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_iterator.h，243 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L243)

<a id="binding-7aaaccfe467c04b0"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，350 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L350-L1086)

<a id="binding-e9e3e41353418342"></a> `PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，707 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L707-L1955)

<a id="binding-e4a639d7eddb746f"></a> `PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，897 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L897)

<a id="binding-fc33d2ad0c4311b7"></a> `PredicatedTileAccessIteratorPredicates`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，85 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L85)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
