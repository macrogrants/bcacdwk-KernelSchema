# PORTABLE gemm · 操作数、布局与 tile 的绑定（16）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-5a4d41eff949ca65"></a> `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，589 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L589)

<a id="binding-81f0159629d6229f"></a> `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，589 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L589)

<a id="binding-7355c52df206cd3a"></a> `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajorInterleaved<4>, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1703 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1703)

<a id="binding-f66aa3e93a1a9976"></a> `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajorInterleaved<4>, Policy_, PartitionsK, PartitionGroupSize>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1703 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1703)

<a id="binding-5d04ad7ed09370b2"></a> `MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::ColumnMajor, Policy_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1046 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1046)

<a id="binding-490af5e8a9e2df75"></a> `MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::ColumnMajor, Policy_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1046 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1046)

<a id="binding-dc306e8b16356ef6"></a> `MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::RowMajor, Policy_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1258 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1258)

<a id="binding-539d21366c208d0b"></a> `MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::RowMajor, Policy_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_simt_tile_iterator.h，1258 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1258)

<a id="binding-a786dd4e52657bbd"></a> `SparseMmaTensorOp`。目标架构采用 `typename Base::ArchTag`；单条指令形状采用 `typename Base::InstructionShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sparse_tensor_op.h，132 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L132-L138)

<a id="binding-5a28c1bae7b41c9c"></a> `SparseMmaTensorOp`。目标架构采用 `typename Base::ArchTag`；单条指令形状采用 `typename Base::InstructionShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sparse_tensor_op.h，132 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L132-L138)

<a id="binding-b17c750be91f3a95"></a> `SparseMmaTensorOp`。目标架构采用 `typename Base::ArchTag`；单条指令形状采用 `typename Base::InstructionShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sparse_tensor_op.h，132 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L132-L138)

<a id="binding-8a7829890cbaccfa"></a> `MmaTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op.h，200 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L200-L206)

<a id="binding-336ec6a87edc095d"></a> `MmaTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op.h，200 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L200-L206)

<a id="binding-50d8129424661aec"></a> `MmaTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op.h，200 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L200-L206)

<a id="binding-3e82ec7509cdc3df"></a> `MmaTensorOpFastF32`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op_fast_f32.h，209 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L209-L242)

<a id="binding-e0a057f2370382ec"></a> `MmaTensorOpFastF32`。目标架构采用 `typename ArchMmaOperator::ArchTag`；A 元素采用 `float`；B 元素采用 `float`；C 元素采用 `float`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op_fast_f32.h，209 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L209-L242)

<a id="binding-097f183eb0a6b3ef"></a> `MmaTensorOpMultiplicandTileAccessIterator::else`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_access_iterator.h，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L127)

<a id="binding-fa440baf71323518"></a> `MmaTensorOpMultiplicandTileAccessIterator::else`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_access_iterator.h，127 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L127)

<a id="binding-b21a19926bf7fd83"></a> `MmaTensorOpMultiplicandTileAccessIterator::else`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_access_iterator.h，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L127)

<a id="binding-c12d4b5b53b34b89"></a> `::add_pointer_offset`。元素类型采用 `int8_t`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，919 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L919-L4436)

<a id="binding-29135e37a6c30679"></a> `::add_pointer_offset`。元素类型采用 `int8_t`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，919 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L919-L4436)

<a id="binding-a7424fed4f4c47bb"></a> `::operator--`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，551 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L551)

<a id="binding-f2083b9a8a20b707"></a> `::operator--`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，551 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L551)

<a id="binding-05672adf4a0a9e9e"></a> `MmaTensorOpAccumulatorTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，4144 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4144)

<a id="binding-b381313c72635d4f"></a> `MmaTensorOpAccumulatorTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，4144 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4144)

<a id="binding-06a694757b61c3f3"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3539 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3539)

<a id="binding-5a080b4e52170db9"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3539 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3539)

<a id="binding-3e12f13cbe422b0f"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3238 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3238)

<a id="binding-d757ce96385d9c18"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3238 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3238)

<a id="binding-e2c911e483a0ec20"></a> `MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3840 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3840)

<a id="binding-b462cd5199efe9cc"></a> `MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，3840 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3840)

<a id="binding-31abbfcddfb29fa3"></a> `MmaTensorOpMultiplicandTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，153 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L153-L3000)

<a id="binding-f7b46cb70c501f16"></a> `MmaTensorOpMultiplicandTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator.h，153 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L153-L3000)

<a id="binding-b47f2cd69aaba306"></a> `SparseMmaTensorOpMetaTileIterator::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_sparse.h，116 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L116)

<a id="binding-391a5e8bdffc1afa"></a> `SparseMmaTensorOpMetaTileIterator::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_sparse.h，116 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L116)

<a id="binding-7cad4d7ce6181ae3"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，646 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L646)

<a id="binding-022a41383b2eb7fd"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，646 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L646)

<a id="binding-af48691e7a232d6f"></a> `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，143 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L143)

<a id="binding-adafa590b11647cf"></a> `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，143 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L143)

<a id="binding-cac2f1033d3b40b2"></a> `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，391 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L391)

<a id="binding-06776576a3db6fdd"></a> `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_wmma.h，391 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L391)

<a id="binding-f6c8a401b316fef0"></a> `MmaTensorOpWmma`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。目标架构采用 `typename Policy::Operator::ArchTag`；单条指令形状采用 `typename Policy::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op_wmma.h，116 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L116-L125)

<a id="binding-86625115f7b210ad"></a> `MmaTensorOpWmma`。编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)。目标架构采用 `typename Policy::Operator::ArchTag`；单条指令形状采用 `typename Policy::Operator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_tensor_op_wmma.h，116 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L116-L125)

<a id="binding-83be86cad30fb978"></a> `MmaWithReductionTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_with_reduction_tensor_op.h，127 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L127-L133)

<a id="binding-b8620954a7df6a9a"></a> `MmaWithReductionTensorOp`。目标架构采用 `typename ArchMmaOperator::ArchTag`；单条指令形状采用 `typename ArchMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_with_reduction_tensor_op.h，127 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L127-L133)

<a id="binding-9939dbe8a419c868"></a> `ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, Policy_, 32, PartitionsK_>::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [scale_bias_tile_iterator.h，136 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L136)

<a id="binding-8876ca745a2e205b"></a> `ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, Policy_, 32, PartitionsK_>::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [scale_bias_tile_iterator.h，136 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L136)

<a id="binding-34a5f3214fe8034a"></a> `ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, Policy_, 32, PartitionsK_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [scale_bias_tile_iterator.h，397 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L397)

<a id="binding-dfdde9dd5dc51048"></a> `ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, Policy_, 32, PartitionsK_>`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [scale_bias_tile_iterator.h，397 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L397)

<a id="binding-7458bca5fc00ff0d"></a> `TileIteratorPlanarComplex`。元素类型采用 `typename TileIterator::Element`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tile_iterator_planar_complex.h，61 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/tile_iterator_planar_complex.h#L61-L76)

<a id="binding-0146c74138fb9c0d"></a> `TileIteratorPlanarComplex`。元素类型采用 `typename TileIterator::Element`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tile_iterator_planar_complex.h，61 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/tile_iterator_planar_complex.h#L61-L76)

<a id="binding-99eccd91de4d7e6e"></a> `AffineRank2ColumnMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，745 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L745)

<a id="binding-44549b76e8b2f1b6"></a> `AffineRank2RowMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，853 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L853)

<a id="binding-110c2f8c6684adba"></a> `AffineRankN`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，605 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L605)

<a id="binding-bcb3c5283d1bdd1c"></a> `ColumnMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，165 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L165)

<a id="binding-ac507645e1bbfced"></a> `ColumnMajorBlockLinear`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1008 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L1008)

<a id="binding-ebbb57a78fc7ce57"></a> `ColumnMajorInterleaved`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，366 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L366)

<a id="binding-4e097cf8c922d40a"></a> `ContiguousMatrix`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，478 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L478)

<a id="binding-7ca502f32da16a07"></a> `GeneralMatrix`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1207 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L1207)

<a id="binding-bb057a4a4a7b03a0"></a> `RowMajor`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，73 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L73)

<a id="binding-a8be54e3079bffe4"></a> `RowMajorBlockLinear`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，1108 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L1108)

<a id="binding-ac6674ec162ae896"></a> `RowMajorInterleaved`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，260 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L260)

<a id="binding-47d19deb7b42a66b"></a> `PitchLinear`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear.h，66 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/pitch_linear.h#L66)

<a id="binding-17ec4ff251e6f21c"></a> `TensorCxRSKx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，429 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L429)

<a id="binding-a7c93492c8581d14"></a> `TensorCxRSKx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，430 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L430)

<a id="binding-3617066737bc2789"></a> `TensorNCHW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，235 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L235)

<a id="binding-7d32f725b6bdc745"></a> `TensorNCHW`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，236 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L236)

<a id="binding-00287b4008a93276"></a> `TensorNCxHWx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，320 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L320)

<a id="binding-9f6f041503cfab6b"></a> `TensorNCxHWx`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，321 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L321)

<a id="binding-08b2b23e3180e0bf"></a> `TensorNDHWC`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，542 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L542)

<a id="binding-778a8a776aad2bb2"></a> `TensorNDHWC`。张量坐标类型采用 `Tensor5DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，543 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L543)

<a id="binding-a323c33104d57d3d"></a> `TensorNHWC`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，88 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor.h#L88)

<a id="binding-137eccbed2091bd3"></a> `TensorNHWC`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor.h，89 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/layout/tensor.h#L89)

<a id="binding-2d33a4ed830b9fc3"></a> `PackedVectorLayout`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [vector.h，58 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/vector.h#L58)

<a id="binding-daf19c1c821874bd"></a> `Quaternion`。元素类型采用 `typename Base::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [quaternion.h，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/quaternion.h#L67)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
