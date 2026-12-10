# SM70 gemm · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## default_mma_core_sm70 · `DefaultMmaCore`

<a id="gate-4a6eb0c4ca080cbc"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L111)

<a id="gate-e301441a7f51b69b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 266 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L266)

<a id="gate-abcce42109c1b29a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 421 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L421)

<a id="gate-12a0bc0aa98298bb"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 576 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L576)

<a id="gate-7fb9befce2289fdd"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L111)

<a id="gate-b6e5f80101d829ac"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L266)

<a id="gate-e5fd0666a1c7a951"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 421 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L421)

<a id="gate-e24829c2e34b8dc7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 576 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L576)

<a id="gate-c4388d7f7dcd438f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L111)

<a id="gate-6b6dcdfaaa961cff"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 266 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L266)

<a id="gate-c34641b058d59bb2"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 421 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L421)

<a id="gate-9eff80125bd0b95b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 576 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L576)

## mma_tensor_op_sm70 · `MmaVoltaTensorOp`

<a id="gate-26e019fd847d0d3c"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 189 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L189)

<a id="gate-cde4e1893e6a7f28"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L189)

<a id="gate-87cb4ed1551519c7"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L189)

<a id="gate-14dddd43ac3bccc7"></a> 同时满足：（`Shape::kM` 可被 `InterleavedTileShape::kM` 整除）；（`Shape::kN` 可被 `InterleavedTileShape::kN` 整除）。 [cute-gemm@37f3a01e 第 136 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L136)

<a id="gate-7142b12f19c9c34a"></a> 同时满足：（`Shape::kM` 可被 `InterleavedTileShape::kM` 整除）；（`Shape::kN` 可被 `InterleavedTileShape::kN` 整除）。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L136)

<a id="gate-b649d5e6272fb5d4"></a> 同时满足：（`Shape::kM` 可被 `InterleavedTileShape::kM` 整除）；（`Shape::kN` 可被 `InterleavedTileShape::kN` 整除）。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L136)

## mma_tensor_op_tile_iterator_sm70 · `::add_pointer_offset`

<a id="gate-358e4a86de10fabf"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 476 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L476)

<a id="gate-8a85a8934d6a3e7d"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L474)

<a id="gate-41aa8a1f5f03cc76"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 474 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L474)

## mma_tensor_op_tile_iterator_sm70 · `MmaVoltaTensorOpAccumulatorTileIterator::Policy`

<a id="gate-4ce9779b3795e743"></a> 同时满足：（`Shape::kRow` 可被 `InterleavedTile::kRow` 整除）；（`Shape::kColumn` 可被 `InterleavedTile::kColumn` 整除）。 [cute-gemm@37f3a01e 第 1187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1187)

<a id="gate-383bb4439bf3ee7c"></a> 同时满足：（`Shape::kRow` 可被 `InterleavedTile::kRow` 整除）；（`Shape::kColumn` 可被 `InterleavedTile::kColumn` 整除）。 [cutlass@e8ecfad7 第 1185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1185)

<a id="gate-000e70ef0aa3a80b"></a> 同时满足：（`Shape::kRow` 可被 `InterleavedTile::kRow` 整除）；（`Shape::kColumn` 可被 `InterleavedTile::kColumn` 整除）。 [cutlass@f3fde583 第 1185 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1185)

<a id="gate-44662ce74c4d54e7"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 1190 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1190)

<a id="gate-71977d26d2ffe83a"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1188)

<a id="gate-9dd9574b67b46eea"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 1188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1188)

## mma_tensor_op_tile_iterator_sm70 · `MmaVoltaTensorOpMultiplicandTileIterator`

<a id="gate-bde6c870121ef88c"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1504 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1504)

<a id="gate-8420e6bc4caad690"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1835 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1835)

<a id="gate-c43d35bad4c72e5e"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 2062 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2062)

<a id="gate-0bf2600fbec85d00"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1502)

<a id="gate-6c694466efe7bd34"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1833 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1833)

<a id="gate-d402bf62b2a3aa3a"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2060 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2060)

<a id="gate-bc88c1d7550fe4f8"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1502)

<a id="gate-1c60b0542ef0defa"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1833 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1833)

<a id="gate-21c722bbc8629745"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2060 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2060)

<a id="gate-22f2206245df798e"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 932 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L932)

<a id="gate-498033aaa7529913"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 930 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L930)

<a id="gate-3dd20966c026c33d"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 930 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L930)

## mma_tensor_op_tile_iterator_sm70 · `MmaVoltaTensorOpMultiplicandTileIteratorCanonicalInner`

<a id="gate-5e01c9f85683bed2"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 2284 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2284)

<a id="gate-9c9c63a94571f77d"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2282)

<a id="gate-d5ad7fd008c1e581"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2282)

## mma_tensor_op_tile_iterator_sm70 · `MmaVoltaTensorOpMultiplicandTileIteratorCanonicalOuter`

<a id="gate-14ad1f4ca9cb48b1"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 2635 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2635)

<a id="gate-1b739b5df0ac6376"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2633 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2633)

<a id="gate-519cba3b454c135b"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2633 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2633)

## mma_tensor_op_tile_iterator_sm70 · `Policy`

<a id="gate-c19dcb5be3f44396"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cute-gemm@37f3a01e 第 140 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L140)

<a id="gate-ac5e8f64f6008338"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L140)

<a id="gate-f0b9e913500adea4"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L140)

<a id="gate-8a92dc5908e87ec0"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 161 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L161)

<a id="gate-96535109f79f8bb4"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 1561 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1561)

<a id="gate-49626690c5d2a49a"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L160)

<a id="gate-c3b69043ac140f59"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 1559 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1559)

<a id="gate-139d26682207e543"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L160)

<a id="gate-1674bf1e0b473309"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 1559 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1559)

## mma_tensor_op_tile_iterator_sm70 · `Policy::add_pointer_offset`

<a id="gate-f4812122d4992ba8"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cute-gemm@37f3a01e 第 456 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L456)

<a id="gate-230a6e47409f22a7"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 455 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L455)

<a id="gate-38cbb83d0890477b"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 455 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L455)

## sgemm_sm70 · `::gemm_device`

<a id="gate-a73007884b8ae606"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L80)

<a id="gate-38920a9ca218185a"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L80)

<a id="gate-5af981a6d950e0cc"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@147f5673 第 80 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L80)

<a id="gate-68b8ad458043d979"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L78)

<a id="gate-9e7342d46917c2ed"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L78)

<a id="gate-9bcf997fd938311b"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@147f5673 第 78 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L78)

<a id="gate-37b931bb34bf6514"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L79)

<a id="gate-758e84b3e947162d"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L79)

<a id="gate-61487ce8a3d5301d"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@147f5673 第 79 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L79)

<a id="gate-c9b425a03f07197d"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L67)

<a id="gate-6c57a522842adf44"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L67)

<a id="gate-f4de48dde13c0c03"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 67 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L67)

<a id="gate-b79574a02cc153be"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L68)

<a id="gate-0806e972a45d0272"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L68)

<a id="gate-050428628c24ef44"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 68 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L68)

<a id="gate-a84df9f4b1f92288"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L69)

<a id="gate-51b0201846667c41"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L69)

<a id="gate-3ce5e365d6606532"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 69 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L69)

<a id="gate-dccb0aa77ee1b7a9"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L62)

<a id="gate-be6c583f26b3e110"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L62)

<a id="gate-1f52194e2c5d8f2b"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@147f5673 第 62 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L62)

<a id="gate-baa6256faba5de52"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L61)

<a id="gate-e0d5a13b75d25a9e"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L61)

<a id="gate-383a05d02b35f701"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@147f5673 第 61 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L61)

<a id="gate-11b2e108e7df4ae2"></a> `shape(tCrA)` 必须等于 `shape(tCsA)`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L148)

<a id="gate-8f01b46597869699"></a> `shape(tCrA)` 必须等于 `shape(tCsA)`。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L148)

<a id="gate-4d067230dac1c820"></a> `shape(tCrA)` 必须等于 `shape(tCsA)`。 [cutlass@147f5673 第 148 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L148)

<a id="gate-8c89ac0722e21941"></a> `shape(tCrB)` 必须等于 `shape(tCsB)`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L149)

<a id="gate-48eb0cff3505369f"></a> `shape(tCrB)` 必须等于 `shape(tCsB)`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L149)

<a id="gate-6d3a0cad0809d35b"></a> `shape(tCrB)` 必须等于 `shape(tCsB)`。 [cutlass@147f5673 第 149 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L149)

<a id="gate-223d045a9fd936a2"></a> `shape(tCrC)` 必须等于 `shape(tCgC)`。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L150)

<a id="gate-f54dedda95bbba83"></a> `shape(tCrC)` 必须等于 `shape(tCgC)`。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L150)

<a id="gate-8b12a059371decae"></a> `shape(tCrC)` 必须等于 `shape(tCgC)`。 [cutlass@147f5673 第 150 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L150)

<a id="gate-e61a4c6eb7ce76b1"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L64)

<a id="gate-d4608cc6676f6426"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L64)

<a id="gate-79b7f9e46d23b911"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@147f5673 第 64 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L64)

<a id="gate-2e5eca988040a303"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L65)

<a id="gate-fff57e3c02d562fe"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 65 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L65)

<a id="gate-9e8251cc051624c3"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@147f5673 第 65 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L65)

<a id="gate-e0e564c3d323cac0"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L71)

<a id="gate-5e05ad4bbd27a11c"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L71)

<a id="gate-f888ebcb159ec7ea"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@147f5673 第 71 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L71)

<a id="gate-3f0779f19dbfbd6d"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L73)

<a id="gate-b8b002ac5e849d53"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L73)

<a id="gate-2918322b2e0d17e3"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@147f5673 第 73 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L73)

<a id="gate-d7edf3ab80428cba"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L72)

<a id="gate-30d3460a45792993"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L72)

<a id="gate-fb2ea7a0a7c53f0a"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@147f5673 第 72 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L72)

<a id="gate-b203c2d5e679a840"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L75)

<a id="gate-ecb5be0333446adb"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L75)

<a id="gate-bac39b22e5037478"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@147f5673 第 75 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L75)

<a id="gate-8823b593a69b14e4"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L76)

<a id="gate-a51a3c84b0f04248"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L76)

[返回SM70 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8ccaedf44)
