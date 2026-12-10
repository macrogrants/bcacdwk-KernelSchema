# SM80 gemm · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_complex_tensor_op_tile_iterator_sm80 · `::add_pointer_offset`

<a id="gate-94d165dc819db28d"></a> `sizeof_bits<Element_>::value` 必须等于 `128`。 [cutlass@f3fde583 第 1147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1147)

<a id="gate-48cd9ef26a4fa647"></a> `sizeof_bits<complex<float>>::value` 必须等于 `64`。 [cute-gemm@37f3a01e 第 2203 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2203)

<a id="gate-99bf4ee92997829f"></a> `sizeof_bits<complex<float>>::value` 必须等于 `64`。 [cutlass@e8ecfad7 第 2203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2203)

<a id="gate-fd51eadb94da69d8"></a> `sizeof_bits<complex<float>>::value` 必须等于 `64`。 [cutlass@f3fde583 第 2203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L2203)

## mma_complex_tensor_op_tile_iterator_sm80 · `MmaTensorOpMultiplicandTileIterator`

<a id="gate-e72c4124b5de4ed0"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 380 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L380)

<a id="gate-4750251eda67e70d"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 605 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L605)

<a id="gate-12e431c5488b8631"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1434 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1434)

<a id="gate-e1588b576ef64461"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1660 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1660)

<a id="gate-536df85f1977e2f3"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L380)

<a id="gate-3447dd57219e32c3"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 605 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L605)

<a id="gate-8fb22b363ce20f07"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1434 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1434)

<a id="gate-6e3e8b9841b35187"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1660 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1660)

<a id="gate-680181ba559f630e"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L380)

<a id="gate-7f18caa70e75fb6e"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 605 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L605)

<a id="gate-e7458d6f5bf993e1"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1434 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1434)

<a id="gate-c1b1ba64d9540bbd"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1660 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1660)

## mma_complex_tensor_op_tile_iterator_sm80 · `Policy`

<a id="gate-dd1d261b88974f6b"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cute-gemm@37f3a01e 第 857 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L857)

<a id="gate-9fa7a909bfb07680"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@e8ecfad7 第 857 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L857)

<a id="gate-f8123a7f95e577b6"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@f3fde583 第 857 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L857)

<a id="gate-b574cbc7ce543fbd"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 862 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L862)

<a id="gate-7fa91898f29c24af"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 862 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L862)

<a id="gate-5bf9278c1b99d811"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 862 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L862)

## mma_gaussian_complex_tensor_op_tile_iterator_sm80 · `Policy`

<a id="gate-efcef389cef1cedf"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cute-gemm@37f3a01e 第 132 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L132)

<a id="gate-336b21f2a4a529f1"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L132)

<a id="gate-35a7f7e72e09f2eb"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L132)

<a id="gate-8f5477a1cd7bd612"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L137)

<a id="gate-97c9aa6173b28d02"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L137)

<a id="gate-7448ed6b8948c866"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L137)

## mma_tensor_op_tile_iterator_sm80 · `::add_pointer_offset`

<a id="gate-721e225eb3cc71a3"></a> 同时满足：（`Shape::kContiguous` 可被 `16` 整除）；（`Shape::kStrided` 可被 `4` 整除）。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L99)

<a id="gate-966883afab9c3986"></a> 同时满足：（`Shape::kContiguous` 可被 `16` 整除）；（`Shape::kStrided` 可被 `4` 整除）。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L99)

<a id="gate-52bb67dc28ce1827"></a> 同时满足：（`Shape::kContiguous` 可被 `16` 整除）；（`Shape::kStrided` 可被 `4` 整除）。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L99)

<a id="gate-d8cc0c254917c53e"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `16` 整除）。 [cute-gemm@37f3a01e 第 854 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L854)

<a id="gate-f5122330cdc22c09"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `16` 整除）。 [cutlass@e8ecfad7 第 854 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L854)

<a id="gate-890f8b31ce0f9fbd"></a> 同时满足：（`Shape::kContiguous` 可被 `4` 整除）；（`Shape::kStrided` 可被 `16` 整除）。 [cutlass@f3fde583 第 854 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L854)

<a id="gate-889c148d3834b00d"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 156 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L156)

<a id="gate-4a13f52bfb841c09"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 911 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L911)

<a id="gate-e6690f27e1417b3d"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L156)

<a id="gate-fd76e50e73212daf"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 911 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L911)

<a id="gate-96df02b8ad8f254e"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L156)

<a id="gate-a19238c3722660a9"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 911 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L911)

<a id="gate-d4424e2b704e3f14"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L96)

<a id="gate-91888b663b38de7f"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 851 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L851)

<a id="gate-c8fbfff89e36d782"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L96)

<a id="gate-ba54d4e734d3052b"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 851 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L851)

<a id="gate-031ea8cfcc8db558"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L96)

<a id="gate-cb60402dfe377b1b"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 851 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L851)

<a id="gate-84536e3c0d320c29"></a> `sizeof_bits<Element_>::value` 必须等于 `64`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L101)

<a id="gate-c39142e14d69b5ec"></a> `sizeof_bits<Element_>::value` 必须等于 `64`。 [cute-gemm@37f3a01e 第 856 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L856)

<a id="gate-d67aa515b6ba4ac9"></a> `sizeof_bits<Element_>::value` 必须等于 `64`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L101)

<a id="gate-4a53d6c3aa1b0201"></a> `sizeof_bits<Element_>::value` 必须等于 `64`。 [cutlass@e8ecfad7 第 856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L856)

<a id="gate-0a2b78f791ac1dfc"></a> `sizeof_bits<Element_>::value` 必须等于 `64`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L101)

<a id="gate-d8cf000c7899203f"></a> `sizeof_bits<Element_>::value` 必须等于 `64`。 [cutlass@f3fde583 第 856 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L856)

## mma_tensor_op_tile_iterator_sm80 · `MmaTensorOpMultiplicandTileIterator`

<a id="gate-a635cd38f7328219"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 399 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L399)

<a id="gate-93abe55eedbd3ed1"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 625 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L625)

<a id="gate-a33a3c4f9e8e24bb"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1175 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1175)

<a id="gate-8487e0dc58cc2780"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1406 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1406)

<a id="gate-460fb01b3ab667eb"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 2008 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2008)

<a id="gate-9162ce328c1d82a9"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 2235 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2235)

<a id="gate-8e989c381c760c0b"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L399)

<a id="gate-94d5d81b5d33ca83"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L625)

<a id="gate-c75367e29d9d2dc4"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1174)

<a id="gate-8ccb489b8e0bd115"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1405)

<a id="gate-579a2b3de16c1aef"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2007 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2007)

<a id="gate-5f1614234d990a71"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2234)

<a id="gate-45c4afed690bd56a"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 399 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L399)

<a id="gate-d4023cd16f56f6d8"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 625 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L625)

<a id="gate-644e55c8635792d0"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1174)

<a id="gate-c806669bb6f7f705"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1405 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1405)

<a id="gate-c253040e1a1351d0"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2007 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2007)

<a id="gate-873bfa160cd758fd"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2234 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2234)

## mma_tensor_op_tile_iterator_sm80 · `MmaTensorOpMultiplicandTileIteratorCanonical::else`

<a id="gate-ac948512e80366f7"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1638 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1638)

<a id="gate-587f7359c769028b"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1637 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1637)

<a id="gate-40b5e0db052b9ad7"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1637 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1637)

## sgemm_sm80 · `::gemm_device`

<a id="gate-10e5991ab11b51e8"></a> `shape(tCrA)` 必须等于 `take<0,3>(shape(tCsA))`。 [cutlass@df18f5e4 第 156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L156)

<a id="gate-6be308f63628c87a"></a> `shape(tCrB)` 必须等于 `take<0,3>(shape(tCsB))`。 [cutlass@df18f5e4 第 157 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L157)

<a id="gate-81ab6c1d8d0be287"></a> `shape(tCrC)` 必须等于 `take<0,3>(shape(tCgC))`。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L165)

<a id="gate-38dcdbac369f3e68"></a> `shape(tCrC)` 必须等于 `take<0,3>(shape(tCgC))`。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L165)

<a id="gate-cc9a24f19d3feb52"></a> `shape(tCrC)` 必须等于 `take<0,3>(shape(tCgC))`。 [cutlass@df18f5e4 第 158 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L158)

<a id="gate-505eb63f4b510977"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的寄存器分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L166)

<a id="gate-28f782175f994a1a"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的寄存器分片的 mode 1 长度`。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L166)

<a id="gate-2c297094f31aee20"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@df18f5e4 第 159 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L159)

<a id="gate-4d49f8987578e482"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L167)

<a id="gate-a789cc17692ff4fa"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 1 长度`。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L167)

<a id="gate-9eb200eb79a13940"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@df18f5e4 第 160 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L160)

<a id="gate-8204ac646932be07"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@df18f5e4 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L161)

<a id="gate-4cc7cd8715e15d80"></a> 当 `编译分支 1` 生效时，`K_BLOCK_MAX` 必须等于 `tXrA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L235)

<a id="gate-3a19ab9b2b1c1ade"></a> 当 `编译分支 1` 生效时，`K_BLOCK_MAX` 必须等于 `tXrA 的 mode 2 长度`。 [cutlass@f3fde583 第 235 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L235)

<a id="gate-f693c43a4908ca4a"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L90)

<a id="gate-c6a908f6d43e1dab"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L90)

<a id="gate-0a4aa7bdff831a11"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L80)

<a id="gate-48e1deca4b076126"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L88)

<a id="gate-d85f0fa3e78a4a5b"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L88)

<a id="gate-293417cabb248a73"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@df18f5e4 第 78 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L78)

<a id="gate-cbb91949df16a32b"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L89)

<a id="gate-43cfb40ec1dddba7"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L89)

<a id="gate-c3ac49b4a1aafdfe"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@df18f5e4 第 79 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L79)

<a id="gate-09c5692597dba25c"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L77)

<a id="gate-aa889282e488b014"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L77)

<a id="gate-dcff95c7384382e7"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 67 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L67)

<a id="gate-4f3e9f39b2f45fcd"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L78)

<a id="gate-7eb59ce354de5be7"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L78)

<a id="gate-910ebca8eb6923fc"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 68 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L68)

<a id="gate-d0a4dbfffcc101fe"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L79)

<a id="gate-7501027bfac89254"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L79)

<a id="gate-71bb95f10da4bd4c"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 69 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L69)

<a id="gate-d0fe426f79d0450d"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L72)

<a id="gate-e237c49899545883"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L72)

<a id="gate-8819455461006eac"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@df18f5e4 第 62 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L62)

<a id="gate-a110da222f9c0f83"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L71)

<a id="gate-79b9c17d00eefd0b"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L71)

[返回SM80 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
