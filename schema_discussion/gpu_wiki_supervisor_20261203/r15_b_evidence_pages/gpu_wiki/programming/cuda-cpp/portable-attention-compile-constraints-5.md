# PORTABLE attention · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## predicated_tile_access_iterator_residual_last · `::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`

<a id="gate-e4e25f53e733bdc0"></a> `ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [cutlass@e8ecfad7 第 940 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L940)

<a id="gate-a87006a78fa6f814"></a> `ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [cutlass@71275920 第 134 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L134)

<a id="gate-9039c6dab9c698dd"></a> `ThreadMap::kElementsPerAccess` 可被 `AccessType::kElements` 整除。 [cutlass@71275920 第 940 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L940)

<a id="gate-8e6c9e92242ab77e"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L101)

<a id="gate-058c903515401367"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 907 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L907)

<a id="gate-ac7f49e78c89bd67"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L101)

<a id="gate-f91b052aa2e7f6cb"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 907 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L907)

## predicated_tile_access_iterator_residual_last · `PredicatedTileAccessIteratorResidualLast`

<a id="gate-aec895c2d165650f"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L460)

<a id="gate-5113af7df466c1c9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 685 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L685)

<a id="gate-6cdc4741145265fe"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1241)

<a id="gate-9208624b73b40938"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1460)

<a id="gate-a3e409ae71bc9f21"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1681)

<a id="gate-5a6006145b02f4a8"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1908 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1908)

<a id="gate-45a41c6a92b9f2e4"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 460 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L460)

<a id="gate-abb35af71040d56a"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 685 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L685)

<a id="gate-f5a0891d81cae3b6"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1241 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1241)

<a id="gate-4e0b7afb527ee355"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1460 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1460)

<a id="gate-47e0fbee22830736"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1681 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1681)

<a id="gate-a8c77b563e4bff22"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1908 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1908)

## predicated_tile_iterator · `PredicatedTileIterator`

<a id="gate-3a14c21c2da8c638"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L159)

<a id="gate-b1addcac1252af9c"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 419 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L419)

<a id="gate-37c54a1351df0755"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1512 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1512)

<a id="gate-e70124d1ff9e3da2"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1705 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1705)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-754660bd5cbca95e"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1098 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1098)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-7e8a3946cdabb647"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1306 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1306)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`

<a id="gate-87f16badf6cb8e17"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 846 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L846)

## predicated_tile_iterator · `PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`

<a id="gate-598ff869ca0d31f6"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 637 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L637)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-ef497bacb8d97a63"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 406 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L406)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-c0143b277c9efc86"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 153 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L153)

## predicated_tile_iterator_2dthreadtile · `PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`

<a id="gate-3d7122defc27ac20"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 603 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L603)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast`

<a id="gate-964dc379e43029ba"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 934 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L934)

<a id="gate-f1220106764413ba"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1225)

<a id="gate-61c4d85f7df03ea6"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1452)

<a id="gate-eb78d11357931a8c"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1681)

<a id="gate-778377c58633b8ac"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 1910 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1910)

<a id="gate-d797ae240271e3a9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 934 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L934)

<a id="gate-d7370ae25a5710a4"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1225 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1225)

<a id="gate-0406f0367391d470"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1452 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1452)

<a id="gate-4f2ffbf1d7355910"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1681 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1681)

<a id="gate-c8535a7d22c8f67a"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1910 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1910)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`

<a id="gate-2960dad62f6c6f3f"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 473 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L473)

<a id="gate-cc17e7748d39a4f4"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 473 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L473)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`

<a id="gate-d2f0ceff99b2d146"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L177)

<a id="gate-09fc1560bcc0a894"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 177 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L177)

## predicated_tile_iterator_residual_last · `PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`

<a id="gate-bf7e8b62eb4a0631"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@e8ecfad7 第 705 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L705)

<a id="gate-5ed646ab0418bb12"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 705 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L705)

## predicated_tile_iterator_triangular_matrix · `PredicatedTileIteratorTriangularMatrix`

<a id="gate-5cc859630d0b7231"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L160)

<a id="gate-b26646fb7f0240df"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L410)

<a id="gate-72db6f217c436ba2"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 623 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L623)

## prefetch · `::cooperative_prefetch`

<a id="gate-c2bf44688f78e91f"></a> `GEngine` 必须满足全局存储条件。 [cutlass@71275920 第 51 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/prefetch.hpp#L51)

## prefetch · `::prefetch`

<a id="gate-303025247042a77f"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`SrcEngine` 必须满足全局存储条件。 [cutlass@71275920 第 121 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/prefetch.hpp#L121)

<a id="gate-5e9cc847a7751b49"></a> 当 `编译分支 defined(CUTE_COPY_ATOM_TMA_SM90_ENABLED)` 生效时，`vec_bits` 最小为 `128`。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/prefetch.hpp#L126)

## prefill · `::BatchPrefillWithPagedKVCacheDevice`

<a id="gate-c162ed5dbfa27260"></a> 当 `编译分支 (__CUDA_ARCH__ < 800)，编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支` 生效时，`DTypeQ 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 2919 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2919)

## prefill · `::k_frag_apply_llama_rope`

<a id="gate-597ae9e21ed0d087"></a> `T 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L284)

## prefill · `::k_smem_inplace_apply_rotary`

<a id="gate-4e29c6a86e0bb44c"></a> 当 `条件分支 (KTraits::NUM_MMA_D_QK == 4 && KTraits::NUM_WARPS_Q == 4)，前项的 else 分支` 生效时，`KTraits::NUM_MMA_D_QK % (2 * KTraits::NUM_WARPS_Q)` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 841 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L841)

<a id="gate-c0e4dc415047fd7c"></a> 当 `条件分支 (KTraits::NUM_MMA_D_QK == 4 && KTraits::NUM_WARPS_Q == 4)` 生效时，`KTraits::NUM_MMA_KV` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 816 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L816)

<a id="gate-eda032c6c383bf66"></a> 当 `条件分支 (KTraits::NUM_MMA_D_QK == 4 && KTraits::NUM_WARPS_Q == 4)` 生效时，`KTraits::NUM_WARPS_KV` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L809)

<a id="gate-eca6a3d2f0d84fd2"></a> `DTypeKV 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L804)

## prefill · `::logits_transform`

<a id="gate-1caa5d24596b9bfe"></a> 当 `编译分支 FP16_QK_REDUCTION_SUPPORTED，前项的 else 分支` 生效时，`DTypeQKAccum`、`__half` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 1054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1054)

## prefill · `::page_produce_kv`

<a id="gate-49d0a5faeb749336"></a> 当 `条件分支 (KTraits::SWIZZLE_MODE_KV == SwizzleMode::k128B)，前项的 else 分支` 生效时，`NUM_MMA_KV * 2` 可被 `NUM_WARPS_Q` 整除。 [flashinfer@0cb2bc9b 第 469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L469)

<a id="gate-2044245fd1db17f8"></a> 当 `条件分支 (KTraits::SWIZZLE_MODE_KV == SwizzleMode::k128B)` 生效时，`NUM_MMA_KV * 4` 可被 `NUM_WARPS_Q` 整除。 [flashinfer@0cb2bc9b 第 444 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L444)

## prefill · `::page_produce_kv_sf`

<a id="gate-b4171369f46cdbc1"></a> `SF_TOTAL_BYTES` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L532)

## prefill · `::produce_kv`

<a id="gate-1117e59b1bfb7e88"></a> 当 `条件分支 (KTraits::SWIZZLE_MODE_KV == SwizzleMode::k128B)，前项的 else 分支` 生效时，`NUM_MMA_KV * 2` 可被 `NUM_WARPS_Q` 整除。 [flashinfer@0cb2bc9b 第 398 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L398)

<a id="gate-0d4e25a27a389486"></a> 当 `条件分支 (KTraits::SWIZZLE_MODE_KV == SwizzleMode::k128B)` 生效时，`NUM_MMA_KV * 4` 可被 `NUM_WARPS_Q` 整除。 [flashinfer@0cb2bc9b 第 373 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L373)

## prefill · `::produce_kv_sf`

<a id="gate-36c85c587bcb2f35"></a> `SF_TOTAL_BYTES` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L613)

## prefill · `::q_smem_inplace_apply_rotary`

<a id="gate-c2b3544132930ea1"></a> 当 `条件分支 (get_warp_idx_kv<KTraits>(tid.z) == 0)` 生效时，`KTraits::NUM_MMA_D_QK` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L737)

## prefill · `::q_smem_inplace_apply_rotary_with_pos`

<a id="gate-9d7273ff60e545bb"></a> 当 `条件分支 (get_warp_idx_kv<KTraits>(tid.z) == 0)` 生效时，`KTraits::NUM_MMA_D_QK` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L773)

## prefill · `KernelTraits`

<a id="gate-9a9019d9f43e4e2a"></a> 当 `编译分支 FP16_QK_REDUCTION_SUPPORTED，前项的 else 分支` 生效时，`DTypeQKAccum`、`__half` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L236)

<a id="gate-873dc20337f5dc28"></a> `NUM_MMA_D_VO` 可被 `NUM_MMA_D_VO_TILE` 整除。 [flashinfer@0cb2bc9b 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L169)

<a id="gate-6c9472f0d2914353"></a> 当 `条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支` 生效时，`DTypeQ 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1757 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1757)

<a id="gate-4050c37a5fcccdad"></a> 当 `编译分支 (__CUDA_ARCH__ < 800)，条件分支 (std::is_same_v<DTypeQ, nv_bfloat16>)，前项的 else 分支` 生效时，`DTypeQ 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 2262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2262)

## print_error · `::host_matrix_to_const_cute_tensor`

<a id="gate-b7d170a5faefe1fd"></a> 当 `条件分支 (std::is_same_v<input_layout_type, cutlass::layout::ColumnMajor>)，前项的 else 分支` 生效时，`input_layout_type`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@71275920 第 238 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/print_error.hpp#L238)

## print_latex · `::print_latex`

<a id="gate-e52fb3e3f7454891"></a> `layout_a 的秩` 最大为 `Int<2>{}`。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L89)

## print_latex · `::print_latex_copy`

<a id="gate-0cc85fbc1175345e"></a> `D 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 346 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L346)

<a id="gate-24467368a0a43d11"></a> `S 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 345 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L345)

## print_latex · `::print_latex_mma`

<a id="gate-1800f6915e3714ea"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 205 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L205)

<a id="gate-8dd1d6d96aa1da65"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 206 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L206)

<a id="gate-7254c0055242f327"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 204 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L204)

## print_latex · `::print_latex_tv`

<a id="gate-7d65e7f6a0f08448"></a> `layout_tv 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 147 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_latex.hpp#L147)

## print_svg · `::print_svg_mma`

<a id="gate-087cb1a073d1c744"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_svg.hpp#L90)

<a id="gate-44bf2e07879e0ee2"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 91 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_svg.hpp#L91)

<a id="gate-705754036e071c98"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_svg.hpp#L89)

## print_tensor · `::print_layout`

<a id="gate-d7d550e6b283f04d"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 50 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_tensor.hpp#L50)

## rank_2k · `::compute_rank2k`

<a id="gate-1b199bd234c6f6b2"></a> 以下任选一项：（`FillModeC` 必须等于 `FillMode::kLower`）；（`FillModeC` 必须等于 `FillMode::kUpper`）。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/rank_2k.h#L85)

<a id="gate-5b4cff9bd6d65901"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/rank_2k.h#L79)

## rank_2k · `Rank2K`

<a id="gate-8cc741aded6b10ad"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 231 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/rank_2k.h#L231)

<a id="gate-f15126128d0438ae"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 246 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/rank_2k.h#L246)

## rank_2k_complex · `::Rank2KComplex`

<a id="gate-66395c85d4619e2e"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 91 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/rank_2k_complex.h#L91)

<a id="gate-f0f6f1548953658e"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 264 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/rank_2k_complex.h#L264)

<a id="gate-087a9129c9c4251c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/rank_2k_complex.h#L90)

## rank_k_complex · `::Rank2KComplex`

<a id="gate-327ca91a40a402cf"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/rank_k_complex.h#L85)

## reverse · `::TEST`

<a id="gate-6066495cbc5e1cd5"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<0>(t_r))>`、`int` 必须满足“类型相同”。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L80)

<a id="gate-b168385a31a2e543"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<1>(t_r))>`、`cute::Int<2>` 必须满足“类型相同”。 [cutlass@71275920 第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L81)

<a id="gate-15fa1b3f313e0032"></a> `CuTe_core / Reverse_Tuple`。 `cute::remove_cvref_t<decltype(get<2>(t_r))>`、`cute::Int<1>` 必须满足“类型相同”。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L82)

<a id="gate-2ea7f00ea402a7a2"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L100)

<a id="gate-547bd204cf4506ff"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@71275920 第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L110)

<a id="gate-b4026a08fdabd1c8"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@71275920 第 121 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L121)

<a id="gate-4c5d8e35503beeb8"></a> `CuTe_core / Reverse_Array`。 `decltype(t_r)`、`reverse_type` 必须满足“类型相同”。 [cutlass@71275920 第 135 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L135)

<a id="gate-e7163fbb85c55062"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `0`。 [cutlass@71275920 第 46 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L46)

<a id="gate-59d0fabdbd39691d"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `0`。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L97)

<a id="gate-d000ed5b0f32f93c"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `1`。 [cutlass@71275920 第 52 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L52)

<a id="gate-78bd5a2e491a5885"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `1`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L106)

<a id="gate-ee30ab0920b07724"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `2`。 [cutlass@71275920 第 59 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L59)

<a id="gate-285f600559800291"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `2`。 [cutlass@71275920 第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L116)

<a id="gate-2cbdb45dcff368ab"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `3`。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L79)

<a id="gate-8ba29b65b5baf386"></a> `CuTe_core / Reverse_Tuple`。 `tuple_size_v<decltype(t_r)>` 必须等于 `5`。 [cutlass@71275920 第 67 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L67)

<a id="gate-1adb1d3002ed7a83"></a> `CuTe_core / Reverse_Array`。 `tuple_size_v<decltype(t_r)>` 必须等于 `5`。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/reverse.cpp#L127)

## rotary · `::copy_rotary_contiguous`

<a id="gate-eb099106ecdfa4ac"></a> `decltype(Cos 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 104 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L104)

<a id="gate-c4b4a64bbf10726c"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 94 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L94)

<a id="gate-e4d87cff38b9af20"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 93 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L93)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
