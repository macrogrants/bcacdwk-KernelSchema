# PORTABLE primitives · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-6535c264b28cb1ac"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，723 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L723)

<a id="binding-4981932a3d0bbdef"></a> `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [ell_predicated_tile_iterator.h，1153 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1153)

<a id="binding-2f0dad7cc633a8b7"></a> `PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_access_iterator.h，91 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L91)

<a id="binding-29cad7ca640ebdc0"></a> `PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_access_iterator.h，265 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L265)

<a id="binding-590ef852131f290d"></a> `PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_iterator.h，90 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L90)

<a id="binding-8944fe137b54f5ed"></a> `PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_scale_bias_vector_iterator.h，243 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L243)

<a id="binding-dbe55ed79974000d"></a> `::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，350 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L350-L1086)

<a id="binding-3ad6d17e6b54ca79"></a> `PredicatedTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，707 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L707-L1955)

<a id="binding-64b5eaac947fbc36"></a> `PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，897 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L897)

<a id="binding-510b864468e7b2ab"></a> `PredicatedTileAccessIteratorPredicates`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator.h，85 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L85)

<a id="binding-f5b2df9b952b26f3"></a> `PredicatedTileAccessIterator2dThreadTile`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_2dthreadtile.h，100 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L100)

<a id="binding-96a0365212c80f79"></a> `PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_2dthreadtile.h，499 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L499)

<a id="binding-00e22103171bc73e"></a> `PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_2dthreadtile.h，678 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L678)

<a id="binding-e460aa6623ca47cb"></a> `PredicatedTileAccessIteratorTriangularMatrix`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_access_iterator_triangular_matrix.h，101 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L101-L731)

<a id="binding-5f3b0f6f936251a8"></a> `PredicatedTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1529 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1529-L1722)

<a id="binding-01e77c85da0cb82c"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1113 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1113)

<a id="binding-4cc0d318e43802c9"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1321 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1321)

<a id="binding-92ce031c245e2112"></a> `PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，862 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L862)

<a id="binding-5e8f6d15d0e2bf6d"></a> `PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，434 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L434)

<a id="binding-5ee1817de2b3e35e"></a> `PredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，175 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L175)

<a id="binding-519e475112b7c5f5"></a> `PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，652 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L652)

<a id="binding-6ddca2b34be5734c"></a> `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_2dthreadtile.h，422 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L422)

<a id="binding-b5d0a8cd9a2a5ad9"></a> `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_2dthreadtile.h，169 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L169)

<a id="binding-c446d95cc86a0fba"></a> `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_2dthreadtile.h，619 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L619)

<a id="binding-47567b452748f8a5"></a> `PredicatedTileIteratorTriangularMatrix`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_triangular_matrix.h，176 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L176-L638)

<a id="binding-1cae2bc4be3a5440"></a> `PredicatedVectorAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_vector_access_iterator.h，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L107)

<a id="binding-fa7b64b69a261db1"></a> `PredicatedVectorAccessIterator< Shape_, WarpShape_, Element_, layout::RowMajor, ElementsPerAccess, EnableResidualAccess >`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_vector_access_iterator.h，298 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L298)

<a id="binding-ab99248c307b6bbb"></a> `RegularScaleBiasVectorAccessIterator< Shape_, Element_, layout::RowMajor>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_scale_bias_vector_access_iterator.h，183 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L183)

<a id="binding-7872bd088399a83f"></a> `RegularScaleBiasVectorAccessIterator<Shape_, Element_, layout::PitchLinear>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_scale_bias_vector_access_iterator.h，81 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L81)

<a id="binding-7fcf92970175ba5e"></a> `RegularTileAccessIterator< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_pitch_linear.h，240 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L240)

<a id="binding-c48cdee80b0835ec"></a> `RegularTileAccessIterator< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_pitch_linear.h，86 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L86)

<a id="binding-afb0f2540c863c2f"></a> `RegularTileAccessIterator< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_pitch_linear.h，337 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L337)

<a id="binding-53115f1df14f9903"></a> `RegularTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op.h，89 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L89-L751)

<a id="binding-5982a2331dc67c1c"></a> `RegularTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear.h，437 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L437)

<a id="binding-0519a0fe627c73fa"></a> `RegularTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear.h，82 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L82)

<a id="binding-10f1b85d2a4246a5"></a> `RegularTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear.h，302 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L302)

<a id="binding-b3a55fd75dd8285f"></a> `RegularTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear_2dthreadtile.h，404 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L404)

<a id="binding-7ec99791577c3e27"></a> `RegularTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear_2dthreadtile.h，91 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L91)

<a id="binding-caadbd92f29a77e4"></a> `RegularTileIterator2dThreadTile<Shape_, Element_, layout::RowMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_pitch_linear_2dthreadtile.h，282 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L282)

<a id="binding-8a15b9d0c0ec55a7"></a> `RegularTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_tensor_op.h，80 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L80-L1022)

<a id="binding-88460214cb0a8bf3"></a> `VectorIterator`。元素类型采用 `typename VectorAccessIterator::Element`；形状采用 `typename VectorAccessIterator::Shape`；张量坐标类型采用 `typename Layout::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [vector_iterator.h，53 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/vector_iterator.h#L53-L56)

<a id="binding-3ace64d13c069c8b"></a> `hh_mm_ss::namespace`。编译分支 _CUDA_STD___CHRONO_HH_MM_SS_H。本实例的数值类型采用 `duration<typename __common_type::rep, ratio<1, __pow10(fractional_width)>>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [hh_mm_ss.h，64 行起](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__chrono/hh_mm_ss.h#L64)

<a id="binding-dc26f243a7a83fb3"></a> `::Functional_plus_f16xN`。元素类型采用 `Array<half_t, kN>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [functional.cu，111 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L111)

<a id="binding-2f29b28bb9179e7c"></a> `Functional / divides_f16x17`。元素类型采用 `Array<T, kN>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [functional.cu，360 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L360)

<a id="binding-622d4b48ac910bbb"></a> `Functional / minus_f16x17`。元素类型采用 `Array<half_t, kN>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [functional.cu，227 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L227)

<a id="binding-ec1c21522698145c"></a> `Functional / multiplies_f16x17`。元素类型采用 `Array<half_t, kN>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [functional.cu，287 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L287)

<a id="binding-d0bbbbe231865832"></a> `Functional / multiply_add_bf16x17`。元素类型采用 `Quaternion<T>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [functional.cu，444 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L444)

<a id="binding-b302308c847ea9c0"></a> `Functional / plus_f16x17`。元素类型采用 `Array<half_t, kN>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [functional.cu，169 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L169)

<a id="binding-798e3d5c8cc49c41"></a> `ContractionKernel`。epilogue 的输出运算采用 `epilogue::collective::DefaultEpilogue<ElementC, StrideC, StrideC, EpilogueThread, gemm::EpilogueDefault>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [contraction.hpp，117 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L117)

<a id="binding-1d9232cc3767be30"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined`。元素类型采用 `int`；形状采用 `layout::PitchLinearShape<64, 4>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，99 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L99-L101)

<a id="binding-c2c2ff80d879142b"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_120x4_transpose4x4`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<128, 4>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，635 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L635-L638)

<a id="binding-e7e70285cb62a01c"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x4`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<128, 4>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，171 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L171-L174)

<a id="binding-40b528d1db0b0817"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x64`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<128, 64>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，245 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L245-L248)

<a id="binding-d49f67c5a6e60398"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_48x29_transpose4x4`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<64, 8>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，719 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L719-L722)

<a id="binding-e52bcd1c401cf493"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x29_transpose4x4`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<64, 8>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，551 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L551-L554)

<a id="binding-a1ce6d3b13f20925"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x32_transpose4x4`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<64, 8>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，467 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L467-L470)

<a id="binding-e7105c7fcd8eb45d"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x64`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<64, 64>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，319 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L319-L322)

<a id="binding-fdaf89e790ad1768"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x8`。元素类型采用 `int8_t`；形状采用 `layout::PitchLinearShape<64, 8>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L393-L396)

<a id="binding-382cc99eb5138dc2"></a> `MultiplicandTileIteratorTestbed`。元素类型采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_tensor_op.cu，110 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L110)

<a id="binding-8618b9bd21de0870"></a> `Rank2KOperation`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementB`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k_operation.h，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/rank_2k_operation.h#L147-L155)

<a id="binding-670e4ab9895419a4"></a> `Rank2KOperationBase`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementB`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_2k_operation.h，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/rank_2k_operation.h#L59-L66)

<a id="binding-bc5c4fb5d6d846b9"></a> `RankKOperation`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementA`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutA`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k_operation.h，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/rank_k_operation.h#L147-L155)

<a id="binding-53af2c8ef11ad5e3"></a> `RankKOperationBase`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementA`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutA`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [rank_k_operation.h，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/rank_k_operation.h#L59-L66)

<a id="binding-ad0575a318054705"></a> `::initialize_reduce_add_linear_combination_cf32_cf32_cf32`。累加元素采用 `complex<float>`；计算元素采用 `complex<float>`；输出元素采用 `complex<float>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_device.cu，220 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L220-L222)

<a id="binding-380744128f817fb2"></a> `::initialize_reduce_add_linear_combination_f16_f16_f16`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_device.cu，50 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L50-L52)

<a id="binding-525c8cbbe220b125"></a> `::initialize_reduce_add_linear_combination_f32_f32_bf16`。累加元素采用 `float`；计算元素采用 `float`；输出元素采用 `bfloat16_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_device.cu，118 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L118-L120)

<a id="binding-e5f9a614f5f5569b"></a> `::initialize_reduce_add_linear_combination_f32_f32_f16`。累加元素采用 `float`；计算元素采用 `float`；输出元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_device.cu，84 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L84-L86)

<a id="binding-d1d4c39f1ebccfc8"></a> `::initialize_reduce_add_linear_combination_f32_f32_f32`。累加元素采用 `float`；计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_device.cu，152 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L152-L154)

<a id="binding-ebbb66e06bfe632c"></a> `::initialize_reduce_add_linear_combination_f64_f64_f64`。累加元素采用 `double`；计算元素采用 `double`；输出元素采用 `double`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_device.cu，186 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_device.cu#L186-L188)

<a id="binding-4f705890d7ae1643"></a> `ReductionOperation`。累加元素采用 `typename Operator::ElementAccumulator`；计算元素采用 `typename Operator::OutputOp::ElementCompute`；输出元素采用 `typename Operator::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduction_operation.h，60 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reduction/reduction_operation.h#L60-L63)

<a id="binding-f203e64d59211303"></a> `SymmOperation`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementB`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm_operation.h，145 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/symm_operation.h#L145-L153)

<a id="binding-ac1249d0908ae636"></a> `SymmOperationBase`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementB`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [symm_operation.h，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/symm_operation.h#L59-L66)

<a id="binding-7d1a5d38b33c5ead"></a> `TrmmOperation`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementB`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm_operation.h，145 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/trmm_operation.h#L145-L155)

<a id="binding-7ff4293a0a8d1ff3"></a> `TrmmOperationBase`。A 元素采用 `typename Operator::ElementA`；累加元素采用 `typename Operator::ElementAccumulator`；B 元素采用 `typename Operator::ElementB`；C 元素采用 `typename Operator::ElementC`；计算元素采用 `typename Operator::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Operator::LayoutA`；B 的存储布局采用 `typename Operator::LayoutB`；C 的存储布局采用 `typename Operator::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [trmm_operation.h，59 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/trmm_operation.h#L59-L69)

<a id="binding-cdb09c551d7b45b3"></a> `HostTensor`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [host_tensor.h，84 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor.h#L84)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1a18788cd)
