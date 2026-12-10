# PORTABLE gemm · 编译时的形状与类型条件（22）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## predicated_tile_access_iterator_residual_last · `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`

<a id="gate-72a96bec1a530bef"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 907 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L907)

## predicated_tile_access_iterator_residual_last · `PredicatedTileAccessIteratorResidualLast`

<a id="gate-a5bb92a5cc119944"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 460 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L460)

<a id="gate-40a47097c576b0e1"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 685 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L685)

<a id="gate-11b29115c293579c"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1241)

<a id="gate-66dd47dca97bff1c"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1460 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1460)

<a id="gate-c9d6136875d0f354"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1681 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1681)

<a id="gate-fa72176356f360ef"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1908 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1908)

## predicated_tile_iterator · `PredicatedTileIterator`

<a id="gate-d71e6b9c0fee8814"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 159 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L159)

<a id="gate-d1a1c848aec556b8"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 419 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L419)

<a id="gate-2a26c44fab522b17"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 1512 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1512)

<a id="gate-7f58db19acdf2a6a"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 1705 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1705)

<a id="gate-791010732bcf58e2"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L159)

<a id="gate-de7f8bc204bee86f"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 419 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L419)

<a id="gate-7b768aa3815fd9cc"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1512 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1512)

<a id="gate-ba8a9743b3a5f9af"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1705 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1705)

<a id="gate-5d629a4fff3d76a4"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 159 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L159)

<a id="gate-024f6e15d3f393f7"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 419 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L419)

<a id="gate-03ced2cde12be6ae"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1512)

<a id="gate-f6b7ef47ee62d2e2"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1705 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1705)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-a645213a2bc3057c"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 1098 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1098)

<a id="gate-142729368c38c179"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1098 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1098)

<a id="gate-68c7c0ce120d5d51"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1098 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1098)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-77fe65aee2b36386"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 1306 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1306)

<a id="gate-9c8b0f8d16745c7d"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1306)

<a id="gate-2baf1ff918232788"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1306 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1306)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-bcaa0bff99055e13"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 846 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L846)

<a id="gate-81c67cee10c6439d"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 846 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L846)

<a id="gate-3332127f1fdff232"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 846 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L846)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`

<a id="gate-2d699fe376fa493e"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 637 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L637)

<a id="gate-75cef9a81ea55679"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 637 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L637)

<a id="gate-1ec783b49aaf43d9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 637 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L637)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-fcc9e8a0f616bb64"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 406 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L406)

<a id="gate-2572bea5cf93c1e8"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 406 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L406)

<a id="gate-0497bfa170367927"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 406 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L406)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-d6fe378a93ae4f86"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 153 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L153)

<a id="gate-6f08b522403de1e7"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L153)

<a id="gate-058f90dc75bd9792"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 153 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L153)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-8ad557a606d1d7c4"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 603 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L603)

<a id="gate-5e94dde3e662b1e9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 603 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L603)

<a id="gate-0176c1909654de3c"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 603 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L603)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast`

<a id="gate-5372e3a7c6596e90"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 934 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L934)

<a id="gate-1803f3d64749aaf9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1225 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1225)

<a id="gate-a3484fd2dc1d3c3f"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1452 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1452)

<a id="gate-901c97b052f3b60b"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1681 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1681)

<a id="gate-a01ec1338cb8f55f"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 1910 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1910)

<a id="gate-bf13ffb7c001f418"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 934 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L934)

<a id="gate-092df3c7d29a9d9e"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1225)

<a id="gate-5f941fef2012bca2"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1452 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1452)

<a id="gate-ba011be3ce5e1ce1"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1681 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1681)

<a id="gate-69a3cca2dead0570"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 1910 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1910)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`

<a id="gate-793750976ec6da99"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 473 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L473)

<a id="gate-0618c0206f6b5490"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 473 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L473)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`

<a id="gate-d9aaeefb151da2b0"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L177)

<a id="gate-ca3cf418cb5fcd58"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 177 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L177)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`

<a id="gate-fb4462756b4f9046"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 705 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L705)

<a id="gate-ce4442dce460d8c7"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 705 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L705)

## predicated_tile_iterator_triangular_matrix · `PredicatedTileIteratorTriangularMatrix`

<a id="gate-07540ad85be809d5"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 160 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L160)

<a id="gate-a878270065f8e924"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 410 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L410)

<a id="gate-911007edb70e3896"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 623 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L623)

<a id="gate-0eacb384a15a66b4"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L160)

<a id="gate-51a347fff83c54c6"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L410)

<a id="gate-12819934bcbc5f19"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@f3fde583 第 623 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L623)

<a id="gate-18f8dd0bf9b9f88f"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 160 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L160)

<a id="gate-59338131a146de43"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 410 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L410)

<a id="gate-e82b3b1341958053"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@df18f5e4 第 623 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L623)

## prefetch · `::cooperative_prefetch`

<a id="gate-65d31fc56ff6e7a2"></a> `GEngine` 必须满足全局存储条件。 [cutlass@f3fde583 第 51 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/prefetch.hpp#L51)

<a id="gate-829087e76539d6bc"></a> `GEngine` 必须满足全局存储条件。 [cutlass@df18f5e4 第 51 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/prefetch.hpp#L51)

## prefetch · `::prefetch`

<a id="gate-8eeb5b8587b09379"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcEngine` 必须满足全局存储条件。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/prefetch.hpp#L121)

<a id="gate-ac57c2b6641acae6"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcEngine` 必须满足全局存储条件。 [cutlass@df18f5e4 第 120 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/prefetch.hpp#L120)

<a id="gate-d5e90f9914ba993e"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/prefetch.hpp#L126)

<a id="gate-ccf87c134a51e5e4"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@df18f5e4 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/prefetch.hpp#L125)

## print_error · `::host_matrix_to_const_cute_tensor`

<a id="gate-adaa8f538272029b"></a> 当 `条件分支 (std::is_same_v<input_layout_type, cutlass::layout::ColumnMajor>)，前项的 else 分支` 生效时，`input_layout_type`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/print_error.hpp#L238)

## print_latex · `::print_latex`

<a id="gate-6723d44b456f9974"></a> `layout_a 的秩` 最大为 `Int<2>{}`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L89)

## print_latex · `::print_latex_copy`

<a id="gate-1a4a7a19c11a7961"></a> `D 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 346 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L346)

<a id="gate-af035e3c3c1b7dcd"></a> `S 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 345 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L345)

## print_latex · `::print_latex_mma`

<a id="gate-82fd66b017415e21"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L205)

<a id="gate-ba9c78476104f6a2"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L206)

<a id="gate-0773990b95f4dd3d"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L204)

## print_latex · `::print_latex_tv`

<a id="gate-d9c28a2c65172894"></a> `layout_tv 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_latex.hpp#L147)

## print_svg · `::print_svg_mma`

<a id="gate-53e0df27aa42df9f"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_svg.hpp#L90)

<a id="gate-2f53b54ab07f71ae"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_svg.hpp#L91)

<a id="gate-04f8a3cdc5461a81"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_svg.hpp#L89)

## print_tensor · `::print_layout`

<a id="gate-62c6b67b076de87b"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 50 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_tensor.hpp#L50)

## rank_2k · `::compute_rank2k`

<a id="gate-9fc112ffb80ba1ad"></a> 以下任选一项：（`FillModeC` 必须等于 `FillMode::kLower`）；（`FillModeC` 必须等于 `FillMode::kUpper`）。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/rank_2k.h#L85)

<a id="gate-7d4f42adab29337f"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/rank_2k.h#L79)

## rank_2k · `Rank2K`

<a id="gate-efce41ee93c1dd58"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/rank_2k.h#L231)

<a id="gate-bdf60cb478ccf2c1"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/rank_2k.h#L246)

<a id="gate-302a22226f3cf381"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 152 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/rank_2k.h#L152)

<a id="gate-45aae3083736fe58"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_2k.h#L152)

<a id="gate-b6c3b06f3bc32f86"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_2k.h#L152)

<a id="gate-da7e0e4194b3d03a"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cutlass@df18f5e4 第 152 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/rank_2k.h#L152)

## rank_2k_complex · `::Rank2KComplex`

<a id="gate-5e45139a10f39d72"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/rank_2k_complex.h#L91)

<a id="gate-1e7f9b8fa812728c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 264 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/rank_2k_complex.h#L264)

<a id="gate-b814f8130f99d3be"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/rank_2k_complex.h#L90)

## rank_2k_grouped · `Rank2KGrouped`

<a id="gate-ae9161b63020c9b6"></a> 同时满足：（`typename Mma1::LayoutC`、`cutlass::layout::RowMajor` 必须满足“类型相同”）；（`typename Mma2::LayoutC`、`cutlass::layout::RowMajor` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 76 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped.h#L76)

<a id="gate-c482c3fd2596d908"></a> 同时满足：（`typename Mma1::LayoutC`、`cutlass::layout::RowMajor` 必须满足“类型相同”）；（`typename Mma2::LayoutC`、`cutlass::layout::RowMajor` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped.h#L76)

<a id="gate-dc14021c4fb92345"></a> 同时满足：（`typename Mma1::LayoutC`、`cutlass::layout::RowMajor` 必须满足“类型相同”）；（`typename Mma2::LayoutC`、`cutlass::layout::RowMajor` 必须满足“类型相同”）。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped.h#L76)

## rank_2k_grouped_problem_visitor · `Rank2KGroupedProblemVisitor`

<a id="gate-b8a36ec4bb55a196"></a> 以下任选一项：（`kFillModeC` 必须等于 `cutlass::FillMode::kLower`）；（`kFillModeC` 必须等于 `cutlass::FillMode::kUpper`）。 [cute-gemm@37f3a01e 第 329 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L329)

<a id="gate-40c7ff1614572c54"></a> 以下任选一项：（`kFillModeC` 必须等于 `cutlass::FillMode::kLower`）；（`kFillModeC` 必须等于 `cutlass::FillMode::kUpper`）。 [cutlass@e8ecfad7 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L329)

<a id="gate-2c3c7f925de2e931"></a> 以下任选一项：（`kFillModeC` 必须等于 `cutlass::FillMode::kLower`）；（`kFillModeC` 必须等于 `cutlass::FillMode::kUpper`）。 [cutlass@f3fde583 第 329 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L329)

## rank_2k_grouped_problem_visitor · `Rank2KGroupedProblemVisitorOffsetHelper`

<a id="gate-e8632875cd7e805d"></a> `ThreadblockShape::kM` 可被 `ThreadblockShape::kN` 整除。 [cute-gemm@37f3a01e 第 196 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L196)

<a id="gate-116cf7fab2bc3d6c"></a> `ThreadblockShape::kM` 可被 `ThreadblockShape::kN` 整除。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L196)

<a id="gate-b6090d828551508a"></a> `ThreadblockShape::kM` 可被 `ThreadblockShape::kN` 整除。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L196)

<a id="gate-9bb17c1eead33582"></a> `ThreadblockShape::kN` 可被 `ThreadblockShape::kM` 整除。 [cute-gemm@37f3a01e 第 227 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L227)

<a id="gate-dd7a91c9f6bea512"></a> `ThreadblockShape::kN` 可被 `ThreadblockShape::kM` 整除。 [cutlass@e8ecfad7 第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L227)

<a id="gate-74456d4b4a414d92"></a> `ThreadblockShape::kN` 可被 `ThreadblockShape::kM` 整除。 [cutlass@f3fde583 第 227 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L227)

## rank_k_complex · `::Rank2KComplex`

<a id="gate-b7bde95b2ebd32a9"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/rank_k_complex.h#L85)

## reverse · `::TEST`

<a id="gate-0475a57fbaedd8bb"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<0>(t_r))>`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L80)

<a id="gate-1d4f7d3f9a82f37b"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<1>(t_r))>`、`cute::Int<2>` 必须满足“类型相同”。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L81)

<a id="gate-54340d847fbe93f7"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<2>(t_r))>`、`cute::Int<1>` 必须满足“类型相同”。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L82)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
