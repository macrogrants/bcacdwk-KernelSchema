# PORTABLE gemm · 编译时的形状与类型条件（19）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_tensor_op_tile_iterator · `Policy::add_pointer_offset`

<a id="gate-e38cbfdaa36e6abd"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cute-gemm@37f3a01e 第 1393 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1393)

<a id="gate-768420fe520ef350"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@e8ecfad7 第 931 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L931)

<a id="gate-59993f535a4446f5"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@e8ecfad7 第 1335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1335)

<a id="gate-6767e36b7c388dd4"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@e8ecfad7 第 2213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2213)

<a id="gate-ec22a825c51dacb5"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@f3fde583 第 931 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L931)

<a id="gate-bfbdbc13e8c56d0e"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@f3fde583 第 1335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1335)

<a id="gate-e562263619eed56c"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@f3fde583 第 2213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2213)

<a id="gate-7dc3cddaa0c5fb22"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cute-gemm@37f3a01e 第 3611 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3611)

<a id="gate-07681149d6d3e941"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@e8ecfad7 第 4440 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4440)

<a id="gate-cb8ee4048948bee8"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@f3fde583 第 4440 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4440)

<a id="gate-60340bd58ffcfe14"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cute-gemm@37f3a01e 第 1397 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1397)

<a id="gate-e5e237714bdefe08"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@e8ecfad7 第 934 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L934)

<a id="gate-9e3478bbaa46aff6"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@e8ecfad7 第 1338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1338)

<a id="gate-701c80ac703fd68d"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@e8ecfad7 第 2217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2217)

<a id="gate-a2649d254c1b7e3d"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@f3fde583 第 934 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L934)

<a id="gate-7c963f059ea4c256"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@f3fde583 第 1338 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1338)

<a id="gate-0c5bcefc04d77a79"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@f3fde583 第 2217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2217)

## mma_tensor_op_tile_iterator · `Policy::operator--`

<a id="gate-ed62ca8b98fabc7a"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cute-gemm@37f3a01e 第 555 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L555)

<a id="gate-1f0b6d4bd61c9e9b"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L555)

<a id="gate-92f36b10ceb12461"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 555 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L555)

<a id="gate-974ffa32ce37df2e"></a> `Shape::kContiguous` 可被 `kLdsOpOuter` 整除。 [cute-gemm@37f3a01e 第 565 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L565)

<a id="gate-8e7691191dd119b3"></a> `Shape::kContiguous` 可被 `kLdsOpOuter` 整除。 [cutlass@e8ecfad7 第 565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L565)

<a id="gate-2ddf49d5d9843f80"></a> `Shape::kContiguous` 可被 `kLdsOpOuter` 整除。 [cutlass@f3fde583 第 565 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L565)

<a id="gate-2a90762c74c02061"></a> `Shape::kStrided` 可被 `kLdsOpInner` 整除。 [cute-gemm@37f3a01e 第 569 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L569)

<a id="gate-92d11d14573af692"></a> `Shape::kStrided` 可被 `kLdsOpInner` 整除。 [cutlass@e8ecfad7 第 569 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L569)

<a id="gate-bea79096839f5dd1"></a> `Shape::kStrided` 可被 `kLdsOpInner` 整除。 [cutlass@f3fde583 第 569 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L569)

## mma_tensor_op_tile_iterator_sparse · `SparseMmaTensorOpMetaTileIterator::Policy::add_pointer_offset`

<a id="gate-635574d78203ce7a"></a> `Shape::kColumn` 可被 `InstructionShape::kColumn` 整除。 [cute-gemm@37f3a01e 第 120 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L120)

<a id="gate-a493805c548f0ae2"></a> `Shape::kColumn` 可被 `InstructionShape::kColumn` 整除。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L120)

<a id="gate-f2a420116e0f31fb"></a> `Shape::kColumn` 可被 `InstructionShape::kColumn` 整除。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L120)

<a id="gate-98d35da185c79e58"></a> `Shape::kColumn` 可被 `kLdsmOpOuter` 整除。 [cute-gemm@37f3a01e 第 130 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L130)

<a id="gate-4c5146065e997492"></a> `Shape::kColumn` 可被 `kLdsmOpOuter` 整除。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L130)

<a id="gate-1080c4b56fdb6fe1"></a> `Shape::kColumn` 可被 `kLdsmOpOuter` 整除。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L130)

<a id="gate-0eea121f31465969"></a> `Shape::kRow` 可被 `kLdsmOpInner` 整除。 [cute-gemm@37f3a01e 第 134 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L134)

<a id="gate-1e6f3a68e4fcbe57"></a> `Shape::kRow` 可被 `kLdsmOpInner` 整除。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L134)

<a id="gate-4b6815c366ae80d2"></a> `Shape::kRow` 可被 `kLdsmOpInner` 整除。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L134)

## mma_tensor_op_tile_iterator_sparse · `SparseMmaTensorOpMetaTileIterator::add_pointer_offset`

<a id="gate-da9ce1a8cc734cf6"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 160 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L160)

<a id="gate-5e03f6fa9ae84d96"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L160)

<a id="gate-326ae72cb4d31530"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L160)

## mma_tensor_op_tile_iterator_wmma · `MmaTensorOpWmmaAccumulatorTileIterator`

<a id="gate-b11aa8e2863c6610"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 673 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L673)

<a id="gate-d84a4ef7c689f233"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L673)

<a id="gate-bb365f1d9abbba29"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cutlass@f3fde583 第 673 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L673)

## mma_tensor_op_tile_iterator_wmma · `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`

<a id="gate-1ccbeb3fb8123a20"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 178 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L178)

<a id="gate-a5b0c8eb4a0936d9"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L178)

<a id="gate-c045651d054012bf"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L178)

<a id="gate-9e5a6a1e30739591"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOperand` 必须等于 `Operand::kA`。 [cute-gemm@37f3a01e 第 168 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L168)

<a id="gate-1d55332f1f8bc22b"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOperand` 必须等于 `Operand::kA`。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L168)

<a id="gate-691dbcaae77347a3"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOperand` 必须等于 `Operand::kA`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L168)

<a id="gate-d0c7957fcb94ee23"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 172 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L172)

<a id="gate-adaf51660ab7249e"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L172)

<a id="gate-66b6655fa896de88"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L172)

## mma_tensor_op_tile_iterator_wmma · `MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`

<a id="gate-dee217c84d451d6d"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 426 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L426)

<a id="gate-ef3578fa63794837"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L426)

<a id="gate-00182c740e17c02c"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 426 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L426)

<a id="gate-74d40b5ab012667f"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOperand` 必须等于 `Operand::kB`。 [cute-gemm@37f3a01e 第 416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L416)

<a id="gate-237b8e8ee86797cb"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOperand` 必须等于 `Operand::kB`。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L416)

<a id="gate-07156d1c471cc573"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，`kOperand` 必须等于 `Operand::kB`。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L416)

<a id="gate-80543c23d001f072"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 420 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L420)

<a id="gate-5dddfb2e600bd5ce"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 420 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L420)

<a id="gate-967a81083dac4f6d"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [cutlass@f3fde583 第 420 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L420)

## mma_tensor_op_wmma · `MmaTensorOpWmma`

<a id="gate-96ff06ab75204da6"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 170 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L170)

<a id="gate-2d9525d9c28b2c6d"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L170)

<a id="gate-35e9937f05fc3dbe"></a> 当 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)` 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [cutlass@f3fde583 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L170)

## mma_tensorop_compute_B_with_f16 · `MmaTensorOpComputeBWithF16`

<a id="gate-b5c0210e7f94351f"></a> `Shape::kK` 可被 `SharedMemoryInstructionShape::kK` 整除。 [flashinfer@0cb2bc9b 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L142)

<a id="gate-a61b083a185b9702"></a> `SharedMemoryInstructionShape::kM` 必须等于 `InstructionShape::kM`。 [flashinfer@0cb2bc9b 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L135)

<a id="gate-ae739311e1e96eda"></a> `SharedMemoryInstructionShape::kN` 必须等于 `InstructionShape::kN`。 [flashinfer@0cb2bc9b 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L137)

<a id="gate-d819464df0a9859f"></a> 以下任选一项：（`ElementA`、`half_t` 必须满足“类型相同”）；（同时满足：（`ElementA`、`bfloat16_t` 必须满足“类型相同”）；（`ArchTag::kMinComputeCapability` 最小为 `80`））；（同时满足：（`ElementA`、`float_e4m3_t` 必须满足“类型相同”）；（`ArchTag::kMinComputeCapability` 最小为 `89`））。 [flashinfer@0cb2bc9b 第 119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L119)

## mma_tensorop_compute_B_with_f16 · `MmaTensorOpComputeBWithF16::operator()`

<a id="gate-7a10cb87124e1a4e"></a> `TransformedFragmentB::kElements` 必须等于 `MmaOperandB::kElements * kExpansionFactor * MmaIterations::kColumn`。 [flashinfer@0cb2bc9b 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L216)

## mma_tensorop_dequantizer · `::add_pointer_offset`

<a id="gate-774acf2448e5d312"></a> `ElementScale 的字节数` 必须大于 `1`。 [flashinfer@0cb2bc9b 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L240)

<a id="gate-b8bfb4cba84395cc"></a> `ElementScale 的字节数` 必须大于 `1`。 [flashinfer@0cb2bc9b 第 394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L394)

## mma_tensorop_dequantizer · `::dequantize`

<a id="gate-7822c5bd2b395c44"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))` 生效时，`ExpandedMmaOperandB::kElements` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L158)

<a id="gate-95290a99de34e084"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))` 生效时，`ExpandedMmaOperandB::kElements` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L210)

<a id="gate-dfca4c4ce6dcc4c1"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))` 生效时，`ExpandedMmaOperandB::kElements * MmaOperator::MmaIterations::kColumn` 必须等于 `FragmentDequantizedOperand::kElements`。 [flashinfer@0cb2bc9b 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L150)

<a id="gate-463fb43a28f55161"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))` 生效时，`ExpandedMmaOperandB::kElements * MmaOperator::MmaIterations::kColumn` 必须等于 `FragmentDequantizedOperand::kElements`。 [flashinfer@0cb2bc9b 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L200)

<a id="gate-25274a69fdd9328b"></a> `ExpandedMmaOperandB::kElements * MmaOperator::MmaIterations::kColumn` 必须等于 `FragmentDequantizedOperand::kElements`。 [flashinfer@0cb2bc9b 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L333)

<a id="gate-60d963c09d001007"></a> `ExpandedMmaOperandB::kElements * MmaOperator::MmaIterations::kColumn` 必须等于 `FragmentDequantizedOperand::kElements`。 [flashinfer@0cb2bc9b 第 368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L368)

## mma_traits · `::mma_unpack`

<a id="gate-0399ad107c69ddee"></a> `TA` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L119)

<a id="gate-c4194fee6cb91f0a"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L120)

<a id="gate-b5bd523e4bc4a773"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 120 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L120)

<a id="gate-0d671d07a4146c2f"></a> `TB` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 120 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L120)

<a id="gate-2794d3c624324d7b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L121)

<a id="gate-967054c9686c096b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 121 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L121)

<a id="gate-fdce006dc4dc2c90"></a> `TC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 121 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L121)

<a id="gate-348b66e246574a32"></a> `TC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L122)

<a id="gate-ef6408d78b0bb643"></a> `TC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L122)

<a id="gate-0c8072a2c9f255b5"></a> `TD` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 118 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L118)

<a id="gate-414aec257d151832"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L119)

<a id="gate-8c8f7c17e62b667b"></a> `TD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 119 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L119)

<a id="gate-fb3dd1f465b1ce5b"></a> 当 `条件分支 (is_same<RegTypeD, void>::value)` 生效时，`DLayout`、`CLayout` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 144 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L144)

<a id="gate-5a2d080872d4900a"></a> 当 `条件分支 (is_same<RegTypeD, void>::value)` 生效时，`typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 143 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L143)

<a id="gate-0e8fd8a70d97d028"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cute-gemm@37f3a01e 第 138 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L138)

<a id="gate-2ab1fff91c76a9a7"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L141)

<a id="gate-d384cebee444af29"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L141)

<a id="gate-33dce88c1feb37a6"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cute-gemm@37f3a01e 第 139 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L139)

<a id="gate-fb69fbe770adc4ab"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L142)

<a id="gate-61994096032da155"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@df18f5e4 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L142)

<a id="gate-0376719f95e9de85"></a> 当 `条件分支 (is_same<RegTypeD, void>::value)，前项的 else 分支` 生效时，`size(rC)` 必须等于 `Int<RegNumC>{}`。 [cute-gemm@37f3a01e 第 170 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L170)

<a id="gate-060f05ed4fc1cbd2"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L144)

<a id="gate-4edfe37a391b9c2f"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L144)

<a id="gate-715feb247d8ffdeb"></a> 当 `条件分支 (is_same<RegTypeD, void>::value)，前项的 else 分支` 生效时，`size(rD)` 必须等于 `Int<RegNumD>{}`。 [cute-gemm@37f3a01e 第 169 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L169)

<a id="gate-2498dff7c1b87fd7"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L143)

<a id="gate-fc9a89384d3012a1"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L143)

## mma_traits · `MMA_Traits`

<a id="gate-28145c25ca77c713"></a> `MMAOperation 的字节数` 必须等于 `0`。 [cute-gemm@37f3a01e 第 75 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L75)

<a id="gate-f46e47fe7df9ef57"></a> `MMAOperation 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 66 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L66)

<a id="gate-a6cdd964a9c8c568"></a> `MMAOperation 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 66 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L66)

## mma_with_reduction_tensor_op · `MmaWithReductionTensorOp`

<a id="gate-9080d9903e434c29"></a> `AccumulatorsInRowMajor` 必须为假。 [cute-gemm@37f3a01e 第 161 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L161)

<a id="gate-c2e8d61acb34df61"></a> `AccumulatorsInRowMajor` 必须为假。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L161)

<a id="gate-216f8434eb244661"></a> `AccumulatorsInRowMajor` 必须为假。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L161)

<a id="gate-411c31feb076aba3"></a> 以下任选一项：（`ElementA`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementA`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 149 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L149)

<a id="gate-ad746ca53a776036"></a> 以下任选一项：（`ElementA`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementA`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L149)

<a id="gate-ac00e9ad6f5796d3"></a> 以下任选一项：（`ElementA`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementA`、`cutlass::bfloat16_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L149)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
