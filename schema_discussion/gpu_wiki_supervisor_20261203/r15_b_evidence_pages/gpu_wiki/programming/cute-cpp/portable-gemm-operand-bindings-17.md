# PORTABLE gemm · 操作数、布局与 tile 的绑定（17）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-fe90d83dc6fe264d"></a> `ReduceSplitK`。累加元素采用 `typename ReductionKernel::ElementAccumulator`；输出元素采用 `typename ReductionKernel::ElementOutput`；形状采用 `typename ReductionKernel::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_split_k.h，55 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/reduce_split_k.h#L55-L61)

<a id="binding-a4d9f5e3f202ec71"></a> `TensorReduction`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce.h，73 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce.h#L73)

<a id="binding-97e7ba88b9ea06cc"></a> `ReduceSplitK`。累加元素采用 `typename ReductionOp::ElementAccumulator`；输出元素采用 `typename OutputOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduce_split_k.h，71 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_split_k.h#L71-L72)

<a id="binding-5694c67e8694259a"></a> `IdentityTensorLayout`。张量坐标类型采用 `Coord<kRank, Index>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref.h，66 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref.h#L66)

<a id="binding-0e6e0f905c38c6be"></a> `TensorRef`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref.h，177 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref.h#L177)

<a id="binding-6aa33f7ed0fccd6c"></a> `TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef<Element, Layout> ref_imag`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_ref_planar_complex.h，129 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L129)

<a id="binding-7d69ea656ad0d980"></a> `TensorView`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_view.h，93 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view.h#L93)

<a id="binding-8091b0794b4f662e"></a> `TensorViewPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorView<Element, Layout> view_imag`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_view_planar_complex.h，94 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view_planar_complex.h#L94)

<a id="binding-f0086099cd2a6320"></a> `Matrix`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [matrix.h，89 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/thread/matrix.h#L89)

<a id="binding-d49523d8ee4f1674"></a> `ConvFilterFormatTransformer`。目标架构采用 SM90。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [filter_format_transformer.hpp，85 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L85)

<a id="binding-cffafa82a02f43ee"></a> `StructuredSparseCompressorUtility`。A 的 stride采用 `gemm::TagToStrideA_t<LayoutATag>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sparse_gemm_compressor.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L68)

<a id="binding-b82c87817c01d169"></a> `StructuredSparseCompressorUtility`。A 的 stride采用 `gemm::TagToStrideA_t<LayoutATag>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sparse_gemm_compressor.hpp，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L68)

<a id="binding-9c606917aa19ca3e"></a> `StructuredSparseCompressorUtility`。A 的 stride采用 `gemm::TagToStrideA_t<LayoutATag>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sparse_gemm_compressor.hpp，67 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L67)

<a id="binding-9e6872b7355687cd"></a> `PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，791 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L791)

<a id="binding-4cfde89a3bd70aed"></a> `PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，791 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L791)

<a id="binding-f7b07a95a4d25107"></a> `PitchLinearStridedWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，365 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L365)

<a id="binding-c8271bfc07f31299"></a> `PitchLinearStridedWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，365 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L365)

<a id="binding-2942bf59ffb58c8c"></a> `PitchLinearStripminedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，72 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L72)

<a id="binding-1690b728349d7ba0"></a> `PitchLinearStripminedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，72 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L72)

<a id="binding-83c17b76f3d2d962"></a> `PitchLinearTilePolicyStripminedThreadContiguous`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，159 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L159)

<a id="binding-004c9d45e0569295"></a> `PitchLinearTilePolicyStripminedThreadContiguous`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，159 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L159)

<a id="binding-f12053a3566e5359"></a> `PitchLinearTilePolicyStripminedThreadStrided`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，187 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L187)

<a id="binding-6b32c27ead86b711"></a> `PitchLinearTilePolicyStripminedThreadStrided`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，187 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L187)

<a id="binding-fc591e44b6dbb753"></a> `PitchLinearWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，224 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L224)

<a id="binding-922a4696237b473b"></a> `PitchLinearWarpRakedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，224 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L224)

<a id="binding-d3cf1ed610ffbae5"></a> `PitchLinearWarpStripedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，652 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L652)

<a id="binding-e01083f735eacbd5"></a> `PitchLinearWarpStripedThreadMap`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [pitch_linear_thread_map.h，652 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L652)

<a id="binding-dade7f974bc7a19e"></a> `TransposePitchLinearThreadMap`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，490 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L490-L493)

<a id="binding-db2ce438248b5822"></a> `TransposePitchLinearThreadMap`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，490 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L490-L493)

<a id="binding-a30b6fe8eae450cb"></a> `TransposePitchLinearThreadMap2DThreadTile`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，877 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L877-L880)

<a id="binding-d19c611d828dab68"></a> `TransposePitchLinearThreadMap2DThreadTile`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，877 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L877-L880)

<a id="binding-d26471371d56f434"></a> `TransposePitchLinearThreadMapSimt`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，591 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L591-L594)

<a id="binding-0147cc9651296532"></a> `TransposePitchLinearThreadMapSimt`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename ThreadMap::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pitch_linear_thread_map.h，591 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L591-L594)

<a id="binding-7ae0280c7e229f0c"></a> `Transpose<ElementCount_, layout::PitchLinearShape<4,4> , int8_t>`。元素类型采用 `int8_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [transpose.h，55 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/thread/transpose.h#L55)

<a id="binding-bbeb6db4f7079dea"></a> `EllPredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，987 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L987-L1182)

<a id="binding-cfb0d8de5d1877ea"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，599 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L599)

<a id="binding-a7a7472d70187e9d"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE EllPredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，89 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L89)

<a id="binding-a74fd11b4117efbc"></a> `EllPredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_access_iterator.h，791 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L791)

<a id="binding-e28704ab7ce683fa"></a> `EllPredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，951 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L951)

<a id="binding-d8948a91b7d611b3"></a> `EllPredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，951 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L951)

<a id="binding-8b1022479087d89b"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，495 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L495)

<a id="binding-0547aede18dffb72"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，495 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L495)

<a id="binding-63a02f7dc5ff760e"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，168 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L168)

<a id="binding-a9b5c0e26a0ead52"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，168 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L168)

<a id="binding-937895f3dee817f8"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，723 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L723)

<a id="binding-53258d611fd84b5c"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，723 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L723)

<a id="binding-7e1714f1f160cef3"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，1153 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1153)

<a id="binding-2845ce19d8230e83"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，1153 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1153)

<a id="binding-759a40c24176e6fb"></a> `PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_access_iterator.h，91 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L91)

<a id="binding-57da418feca61196"></a> `PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_access_iterator.h，265 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L265)

<a id="binding-a9bf90b140aaf2ec"></a> `PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_iterator.h，90 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L90)

<a id="binding-6740112050ec862f"></a> `PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_iterator.h，243 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L243)

<a id="binding-6008f0f33b7a9b8e"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，350 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L350-L1086)

<a id="binding-6ef13294a553e373"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，350 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L350-L1086)

<a id="binding-3d4c4d818433e9c0"></a> `PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，707 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L707-L1955)

<a id="binding-b5f8674234efb3c7"></a> `PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，707 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L707-L1955)

<a id="binding-6a63b44bfd59beb3"></a> `PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，897 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L897)

<a id="binding-2f329036924b30aa"></a> `PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，897 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L897)

<a id="binding-6b0f742b73195f4a"></a> `PredicatedTileAccessIteratorPredicates`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，85 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L85)

<a id="binding-a75339c0de6daa1e"></a> `PredicatedTileAccessIteratorPredicates`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，85 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L85)

<a id="binding-4e26c0d690fdc4e4"></a> `PredicatedTileAccessIterator2dThreadTile`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_2dthreadtile.h，100 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L100)

<a id="binding-166b4ec0cc284c6e"></a> `PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_2dthreadtile.h，499 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L499)

<a id="binding-f50aa0ed4e96d20d"></a> `PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_2dthreadtile.h，678 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L678)

<a id="binding-7837a65ce5be76e6"></a> `PredicatedTileAccessIteratorTriangularMatrix`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_triangular_matrix.h，101 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L101-L731)

<a id="binding-ef9e064100ffbc8b"></a> `PredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1529 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1529-L1722)

<a id="binding-cbbcf3d0ebc2fe80"></a> `PredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1529 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1529-L1722)

<a id="binding-15114ecd039419df"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1113 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1113)

<a id="binding-1216cbf6cb7b98d5"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1113 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1113)

<a id="binding-fbe71096b9aea286"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1321 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1321)

<a id="binding-2884aaca120d22b2"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1321 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1321)

<a id="binding-4f052432de2ebe92"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，862 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L862)

<a id="binding-a19cc97ee7da720d"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，862 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L862)

<a id="binding-69178ee5faca6351"></a> `PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，434 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L434)

<a id="binding-6bcddb3608b91365"></a> `PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，434 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L434)

<a id="binding-f258f359f7499d7a"></a> `PredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，175 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L175)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
