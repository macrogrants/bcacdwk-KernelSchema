# PORTABLE gemm · 构建器与关联类型（22）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-424678c999fff8"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-424678c999fff8-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1312)

<a id="type-424678c999fff8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1319)

<a id="type-6f8c679374a58c"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-6f8c679374a58c-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L853)

<a id="type-6f8c679374a58c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L860)

<a id="type-6f8c679374a58c-95b4de"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L871)

<a id="type-f417fdac598bd7"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-f417fdac598bd7-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L853)

<a id="type-f417fdac598bd7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L860)

<a id="type-f417fdac598bd7-95b4de"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L871)

<a id="type-8d74b4db656627"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-8d74b4db656627-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L853)

<a id="type-8d74b4db656627-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L860)

<a id="type-8d74b4db656627-95b4de"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L871)

<a id="type-613309ad13bb84"></a> **`PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-613309ad13bb84-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L425)

<a id="type-613309ad13bb84-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L432)

<a id="type-55dced4d65a7cd"></a> **`PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-55dced4d65a7cd-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L425)

<a id="type-55dced4d65a7cd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L432)

<a id="type-b6ccdba8f1d01b"></a> **`PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-b6ccdba8f1d01b-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L425)

<a id="type-b6ccdba8f1d01b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L432)

<a id="type-f5b7a58cfa3f90"></a> **`PredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-f5b7a58cfa3f90-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L166)

<a id="type-f5b7a58cfa3f90-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L173)

<a id="type-f5b7a58cfa3f90-a69275"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather, PermuteLayout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L184)

<a id="type-ff208b7d42a6c5"></a> **`PredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-ff208b7d42a6c5-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L166)

<a id="type-ff208b7d42a6c5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L173)

<a id="type-ff208b7d42a6c5-a69275"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather, PermuteLayout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L184)

<a id="type-3eb88b095c6a9f"></a> **`PredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-3eb88b095c6a9f-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L166)

<a id="type-3eb88b095c6a9f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L173)

<a id="type-3eb88b095c6a9f-a69275"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather, PermuteLayout>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L184)

<a id="type-4d41af259a792b"></a> **`PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-4d41af259a792b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L643)

<a id="type-4d41af259a792b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L650)

<a id="type-e08b1a77b2f40f"></a> **`PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-e08b1a77b2f40f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L643)

<a id="type-e08b1a77b2f40f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L650)

<a id="type-3414e65cafe68e"></a> **`PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-3414e65cafe68e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L643)

<a id="type-3414e65cafe68e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L650)

<a id="type-9934379689f7b7"></a> **`PredicatedTileIteratorResidualLast`**。

<a id="type-9934379689f7b7-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1232)

<a id="type-9934379689f7b7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1239)

<a id="type-9934379689f7b7-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1459)

<a id="type-9934379689f7b7-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1689)

<a id="type-9934379689f7b7-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1918)

<a id="type-44f070ff2df8c2"></a> **`PredicatedTileIteratorResidualLast`**。

<a id="type-44f070ff2df8c2-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1232)

<a id="type-44f070ff2df8c2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1239)

<a id="type-44f070ff2df8c2-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1459)

<a id="type-44f070ff2df8c2-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1689)

<a id="type-44f070ff2df8c2-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1918)

<a id="type-85ae50593f1502"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-85ae50593f1502-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L941)

<a id="type-85ae50593f1502-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L948)

<a id="type-85ae50593f1502-ba52da"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L962)

<a id="type-84ccddd63ac97c"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-84ccddd63ac97c-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L941)

<a id="type-84ccddd63ac97c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L948)

<a id="type-84ccddd63ac97c-ba52da"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L962)

<a id="type-f5354de9bc0527"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-f5354de9bc0527-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L480)

<a id="type-f5354de9bc0527-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L487)

<a id="type-064c575551fc8d"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-064c575551fc8d-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L480)

<a id="type-064c575551fc8d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L487)

<a id="type-a7a966dcfa4cfa"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-a7a966dcfa4cfa-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L184)

<a id="type-a7a966dcfa4cfa-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L191)

<a id="type-a7a966dcfa4cfa-7e780c"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L205)

<a id="type-0ecd179e3977f5"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-0ecd179e3977f5-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L184)

<a id="type-0ecd179e3977f5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L191)

<a id="type-0ecd179e3977f5-7e780c"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L205)

<a id="type-b06b88f31e4bb3"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-b06b88f31e4bb3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L712)

<a id="type-b06b88f31e4bb3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L719)

<a id="type-fa02063e168625"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-fa02063e168625-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L712)

<a id="type-fa02063e168625-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L719)

<a id="type-1ccc4d0c7edf1b"></a> **`PredicatedTileIteratorTriangularMatrix`**。

<a id="type-1ccc4d0c7edf1b-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L167)

<a id="type-1ccc4d0c7edf1b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L174)

<a id="type-1ccc4d0c7edf1b-6eda05"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorTriangularMatrix<Shape, Element, Layout, kAdvanceRank, ThreadMap, kSideMode, kFillMode, kDiagType, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L185)

<a id="type-1ccc4d0c7edf1b-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L416)

<a id="type-1ccc4d0c7edf1b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L629)

<a id="type-04992b143b0325"></a> **`PredicatedTileIteratorTriangularMatrix`**。

<a id="type-04992b143b0325-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L167)

<a id="type-04992b143b0325-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L174)

<a id="type-04992b143b0325-6eda05"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorTriangularMatrix<Shape, Element, Layout, kAdvanceRank, ThreadMap, kSideMode, kFillMode, kDiagType, AccessType>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L185)

<a id="type-04992b143b0325-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L416)

<a id="type-04992b143b0325-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L629)

<a id="type-2e2f035fa65b53"></a> **`PredicatedTileIteratorTriangularMatrix`**。

<a id="type-2e2f035fa65b53-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L167)

<a id="type-2e2f035fa65b53-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L174)

<a id="type-2e2f035fa65b53-6eda05"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorTriangularMatrix<Shape, Element, Layout, kAdvanceRank, ThreadMap, kSideMode, kFillMode, kDiagType, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L185)

<a id="type-2e2f035fa65b53-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L416)

<a id="type-2e2f035fa65b53-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L629)

<a id="type-050fd97f604d3b"></a> **`PredicatedVectorAccessIterator < Shape_, WarpShape_, Element_, layout::PitchLinear, ElementsPerAccess, EnableResidualAccess >::CUTLASS_HOST_DEVICE PredicatedVectorAccessIterator`**。

<a id="type-050fd97f604d3b-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L100)

<a id="type-050fd97f604d3b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L105)

<a id="type-992b3166396034"></a> **`PredicatedVectorAccessIterator < Shape_, WarpShape_, Element_, layout::PitchLinear, ElementsPerAccess, EnableResidualAccess >::CUTLASS_HOST_DEVICE PredicatedVectorAccessIterator`**。

<a id="type-992b3166396034-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L100)

<a id="type-992b3166396034-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L105)

<a id="type-b268a3c881f9bf"></a> **`PredicatedVectorAccessIterator< Shape_, WarpShape_, Element_, layout::RowMajor, ElementsPerAccess, EnableResidualAccess >`**。

<a id="type-b268a3c881f9bf-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L291)

<a id="type-b268a3c881f9bf-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L296)

<a id="type-dd2f520687702a"></a> **`PredicatedVectorAccessIterator< Shape_, WarpShape_, Element_, layout::RowMajor, ElementsPerAccess, EnableResidualAccess >`**。

<a id="type-dd2f520687702a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L291)

<a id="type-dd2f520687702a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L296)

<a id="type-8bf2e46049530e"></a> **`ProblemVisitorRunner`**。

<a id="type-8bf2e46049530e-b4c2ae"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `ProblemVisitorKernel<ProblemVisitor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L217)

<a id="type-802625a39fe915"></a> **`ProblemVisitorRunner`**。

<a id="type-802625a39fe915-b4c2ae"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `ProblemVisitorKernel<ProblemVisitor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L175)

<a id="type-238f88c962e0dc"></a> **`ProblemVisitorRunner`**。

<a id="type-238f88c962e0dc-b4c2ae"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `ProblemVisitorKernel<ProblemVisitor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L175)

<a id="type-7c9b83774e0cf8"></a> **`ProblemVisitorRunner`**。

<a id="type-7c9b83774e0cf8-b4c2ae"></a> 最终 kernel 类型 `BaseKernel` 在此特化采用 `ProblemVisitorKernel<ProblemVisitor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L217)

<a id="type-59def678b5cf19"></a> **`Rank2KGrouped`**。

<a id="type-59def678b5cf19-611712"></a> 矩阵乘加路径 `Mma` 在此特化采用 `Mma1_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped.h#L81)

<a id="type-dd5dba45c2db1c"></a> **`Rank2KGrouped`**。

<a id="type-dd5dba45c2db1c-611712"></a> 矩阵乘加路径 `Mma` 在此特化采用 `Mma1_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped.h#L81)

<a id="type-98ca4926a5e360"></a> **`Rank2KGrouped`**。

<a id="type-98ca4926a5e360-611712"></a> 矩阵乘加路径 `Mma` 在此特化采用 `Mma1_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped.h#L81)

<a id="type-f26f9a7d98d7ad"></a> **`Rank2KUniversal`**。

<a id="type-f26f9a7d98d7ad-227096"></a> 坐标到存储偏移的映射 `LayoutBT` 随 `Mma1::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_universal.h#L76)

<a id="type-f26f9a7d98d7ad-348811"></a> 坐标到存储偏移的映射 `LayoutAT` 随 `Mma2::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_universal.h#L82)

<a id="type-48e03515792d18"></a> **`Rank2KUniversal`**。

<a id="type-48e03515792d18-227096"></a> 坐标到存储偏移的映射 `LayoutBT` 随 `Mma1::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_universal.h#L76)

<a id="type-48e03515792d18-348811"></a> 坐标到存储偏移的映射 `LayoutAT` 随 `Mma2::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_universal.h#L82)

<a id="type-d991123e6f7d02"></a> **`Rank2KUniversal`**。

<a id="type-d991123e6f7d02-227096"></a> 坐标到存储偏移的映射 `LayoutBT` 随 `Mma1::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_universal.h#L76)

<a id="type-d991123e6f7d02-348811"></a> 坐标到存储偏移的映射 `LayoutAT` 随 `Mma2::IteratorB` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_universal.h#L82)

<a id="type-1906df0dc519e1"></a> **`ReduceAdd`**。

<a id="type-1906df0dc519e1-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/thread/reduction_operators.h#L68)

<a id="type-1906df0dc519e1-571a55"></a> 每线程片段类型 `FragmentElement` 在此特化采用 `Array<Element, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/thread/reduction_operators.h#L69)

<a id="type-e5c0696c51edc8"></a> **`ReduceAdd`**。

<a id="type-e5c0696c51edc8-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/thread/reduction_operators.h#L68)

<a id="type-e5c0696c51edc8-571a55"></a> 每线程片段类型 `FragmentElement` 在此特化采用 `Array<Element, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/thread/reduction_operators.h#L69)

<a id="type-39c31c811d6f15"></a> **`ReduceSplitK`**。

<a id="type-39c31c811d6f15-57a433"></a> 元素或操作数表示 `ElementWorkspace` 随 `ReductionOp` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_split_k.h#L70)

<a id="type-39c31c811d6f15-9075a3"></a> 张量引用将元素 `ElementWorkspace` 与实际布局 行主序 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_split_k.h#L74)

<a id="type-39c31c811d6f15-8655f3"></a> 张量引用将元素 `ElementOutput` 与实际布局 行主序 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_split_k.h#L75)

<a id="type-39c31c811d6f15-87ae4f"></a> 坐标步长 `StrideIndex` 随 `WorkspaceTensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_split_k.h#L76)

<a id="type-39c31c811d6f15-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_split_k.h#L79)

<a id="type-a0b22be9fbcd6c"></a> **`ReduceSplitK`**。

<a id="type-a0b22be9fbcd6c-57a433"></a> 元素或操作数表示 `ElementWorkspace` 随 `ReductionOp` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_split_k.h#L70)

<a id="type-a0b22be9fbcd6c-9075a3"></a> 张量引用将元素 `ElementWorkspace` 与实际布局 行主序 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_split_k.h#L74)

<a id="type-a0b22be9fbcd6c-8655f3"></a> 张量引用将元素 `ElementOutput` 与实际布局 行主序 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_split_k.h#L75)

<a id="type-a0b22be9fbcd6c-87ae4f"></a> 坐标步长 `StrideIndex` 随 `WorkspaceTensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_split_k.h#L76)

<a id="type-a0b22be9fbcd6c-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_split_k.h#L79)

<a id="type-11677f9f44dbde"></a> **`ReduceSplitKTestbed`**。

<a id="type-11677f9f44dbde-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L74)

<a id="type-f18bf903b836a7"></a> **`ReductionFunctionalKeyHasher`**。

<a id="type-f18bf903b836a7-e2d283"></a> 运算类型 `ReductionOperationFunctionalMap` 在此特化采用 `std::unordered_map< ReductionFunctionalKey, library::Operation const *, ReductionFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/operation_table.h#L681)

<a id="type-ae2c5f8eac89f5"></a> **`ReductionFunctionalKeyHasher`**。

<a id="type-ae2c5f8eac89f5-e2d283"></a> 运算类型 `ReductionOperationFunctionalMap` 在此特化采用 `std::unordered_map< ReductionFunctionalKey, library::Operation const *, ReductionFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/operation_table.h#L858)

<a id="type-407323190b783d"></a> **`RegularScaleBiasVectorAccessIterator< Shape_, Element_, layout::RowMajor>`**。

<a id="type-407323190b783d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L177)

<a id="type-407323190b783d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L182)

<a id="type-f5240ba32ade56"></a> **`RegularScaleBiasVectorAccessIterator< Shape_, Element_, layout::RowMajor>`**。

<a id="type-f5240ba32ade56-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L177)

<a id="type-f5240ba32ade56-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L182)

<a id="type-715a5932547d15"></a> **`RegularScaleBiasVectorAccessIterator<Shape_, Element_, layout::PitchLinear>`**。

<a id="type-715a5932547d15-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L75)

<a id="type-715a5932547d15-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L80)

<a id="type-d55aed5ba6a653"></a> **`RegularScaleBiasVectorAccessIterator<Shape_, Element_, layout::PitchLinear>`**。

<a id="type-d55aed5ba6a653-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L75)

<a id="type-d55aed5ba6a653-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L80)

<a id="type-8678a36d51ec50"></a> **`RegularTileAccessIterator`**。

<a id="type-8678a36d51ec50-d4d2ea"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<sizeof_bits<Element_>::value, int(128 / sizeof(Element_))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L77)

<a id="type-8678a36d51ec50-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L85)

<a id="type-8678a36d51ec50-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L87)

<a id="type-8678a36d51ec50-440cd0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, int(128 / sizeof(Element_))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L253)

<a id="type-8678a36d51ec50-6cb107"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, int(128 / sizeof(Element_))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L350)

<a id="type-8678a36d51ec50-71d89d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L446)

<a id="type-8678a36d51ec50-78145d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L645)

<a id="type-8678a36d51ec50-24406e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L741)

<a id="type-c855e79811ea05"></a> **`RegularTileAccessIterator`**。

<a id="type-c855e79811ea05-358df8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L77)

<a id="type-c855e79811ea05-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L86)

<a id="type-c855e79811ea05-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L88)

<a id="type-c855e79811ea05-74a79e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L254)

<a id="type-c855e79811ea05-ba4e85"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L351)

<a id="type-c855e79811ea05-71d89d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L447)

<a id="type-c855e79811ea05-78145d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L646)

<a id="type-c855e79811ea05-24406e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L742)

<a id="type-2f972c9fd217dc"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-2f972c9fd217dc-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L232)

<a id="type-2f972c9fd217dc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L239)

<a id="type-09a0d736c21db9"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-09a0d736c21db9-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L232)

<a id="type-09a0d736c21db9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L239)

<a id="type-3c73b3621950b4"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-3c73b3621950b4-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L77)

<a id="type-3c73b3621950b4-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L83)

<a id="type-3c73b3621950b4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L85)

<a id="type-5661dd3ec02c5b"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-5661dd3ec02c5b-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L77)

<a id="type-5661dd3ec02c5b-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L83)

<a id="type-5661dd3ec02c5b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L85)

<a id="type-34fb590a4250f5"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-34fb590a4250f5-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L329)

<a id="type-34fb590a4250f5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L336)

<a id="type-997892c06b5992"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-997892c06b5992-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L329)

<a id="type-997892c06b5992-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L336)

<a id="type-f580af49b81f8e"></a> **`RegularTileAccessIteratorDirectConv`**。

<a id="type-f580af49b81f8e-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L397)

<a id="type-f580af49b81f8e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L404)

<a id="type-f580af49b81f8e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L501)

<a id="type-9f2a7e3531fd6c"></a> **`RegularTileAccessIteratorDirectConv`**。

<a id="type-9f2a7e3531fd6c-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L397)

<a id="type-9f2a7e3531fd6c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L404)

<a id="type-9f2a7e3531fd6c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L501)

<a id="type-d8de23bd7746a5"></a> **`RegularTileAccessIteratorDirectConv< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, false, Alignment>::set_iteration_index`**。

<a id="type-d8de23bd7746a5-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L88)

<a id="type-d8de23bd7746a5-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L94)

<a id="type-d8de23bd7746a5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L96)

<a id="type-bbd835242083e4"></a> **`RegularTileAccessIteratorDirectConv< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, false, Alignment>::set_iteration_index`**。

<a id="type-bbd835242083e4-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L88)

<a id="type-bbd835242083e4-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L94)

<a id="type-bbd835242083e4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L96)

<a id="type-692fb4f6528e07"></a> **`RegularTileAccessIteratorDirectConv< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_,true, Alignment>::set_iteration_index`**。

<a id="type-692fb4f6528e07-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L241)

<a id="type-692fb4f6528e07-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L247)

<a id="type-692fb4f6528e07-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L249)

<a id="type-cb4b0e933a5097"></a> **`RegularTileAccessIteratorDirectConv< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_,true, Alignment>::set_iteration_index`**。

<a id="type-cb4b0e933a5097-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L241)

<a id="type-cb4b0e933a5097-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L247)

<a id="type-cb4b0e933a5097-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L249)

<a id="type-8e8f8bc4a43ca4"></a> **`RegularTileIterator`**。

<a id="type-8e8f8bc4a43ca4-358df8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L70)

<a id="type-8e8f8bc4a43ca4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L79)

<a id="type-8e8f8bc4a43ca4-74a79e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L245)

<a id="type-8e8f8bc4a43ca4-ba4e85"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L366)

<a id="type-8e8f8bc4a43ca4-71d89d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L488)

<a id="type-8e8f8bc4a43ca4-78145d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L646)

<a id="type-8e8f8bc4a43ca4-24406e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L754)

<a id="type-8e8f8bc4a43ca4-33ba6c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandRowMajorInterleaved<sizeof_bits<Element_>::value, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L862)

<a id="type-8e8f8bc4a43ca4-74be9e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandColumnMajorInterleaved<sizeof_bits<Element_>::value, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L1012)

<a id="type-ecdc196260c16a"></a> **`RegularTileIterator`**。

<a id="type-ecdc196260c16a-c68f93"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<sizeof_bits<Element_>::value, int(128 / sizeof(Element))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L70)

<a id="type-ecdc196260c16a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L79)

<a id="type-ecdc196260c16a-355155"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, int(128 / sizeof(Element))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L245)

<a id="type-ecdc196260c16a-355012"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, int(128 / sizeof(Element))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L366)

<a id="type-ecdc196260c16a-71d89d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L488)

<a id="type-ecdc196260c16a-78145d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L646)

<a id="type-ecdc196260c16a-24406e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L754)

<a id="type-ecdc196260c16a-33ba6c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandRowMajorInterleaved<sizeof_bits<Element_>::value, InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L862)

<a id="type-ecdc196260c16a-74be9e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandColumnMajorInterleaved<sizeof_bits<Element_>::value, InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L1012)

<a id="type-5619e6b6259c71"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-5619e6b6259c71-b5b490"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L395)

<a id="type-5619e6b6259c71-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L403)

<a id="type-5619e6b6259c71-4fcf29"></a> 线程到元素的映射 `PitchLinearThreadMap` 在此特化采用 `PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kRow, Shape::kColumn>, ThreadMap::kThreads, ThreadMap::ThreadAccessShape::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L407)

<a id="type-1e1414f710d915"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-1e1414f710d915-b5b490"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L395)

<a id="type-1e1414f710d915-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L403)

<a id="type-1e1414f710d915-4fcf29"></a> 线程到元素的映射 `PitchLinearThreadMap` 在此特化采用 `PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kRow, Shape::kColumn>, ThreadMap::kThreads, ThreadMap::ThreadAccessShape::kCount >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L407)

<a id="type-f78b26a5e05eb1"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-f78b26a5e05eb1-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L81)

<a id="type-f78b26a5e05eb1-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L88)

<a id="type-f78b26a5e05eb1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L90)

<a id="type-7019653ebdc010"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-7019653ebdc010-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L81)

<a id="type-7019653ebdc010-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L88)

<a id="type-7019653ebdc010-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L90)

<a id="type-dee0d875a81335"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::RowMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-dee0d875a81335-e89c43"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L273)

<a id="type-dee0d875a81335-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L281)

<a id="type-c2b4d71084f6c1"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::RowMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-c2b4d71084f6c1-e89c43"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L273)

<a id="type-c2b4d71084f6c1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L281)

<a id="type-e36e9d2d85a02d"></a> **`RegularTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-e36e9d2d85a02d-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L428)

<a id="type-e36e9d2d85a02d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L436)

<a id="type-a67e8c9700e1fa"></a> **`RegularTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-a67e8c9700e1fa-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L428)

<a id="type-a67e8c9700e1fa-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L436)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
