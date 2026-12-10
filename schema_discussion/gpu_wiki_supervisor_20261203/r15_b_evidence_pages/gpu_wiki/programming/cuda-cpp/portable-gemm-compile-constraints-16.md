# PORTABLE gemm · 编译时的形状与类型条件（16）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_complex_tensor_op · `MmaComplexTensorOp`

<a id="gate-8c469213c99e1bba"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 985 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L985)

<a id="gate-aa5272a6eca89294"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@df18f5e4 第 385 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L385)

<a id="gate-bd300fe1db88ae34"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@df18f5e4 第 677 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L677)

<a id="gate-f8c442dc73ce6007"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@df18f5e4 第 985 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L985)

<a id="gate-4f0722fe2d2dfb24"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cute-gemm@37f3a01e 第 410 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L410)

<a id="gate-641099aaaa8cfc61"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cute-gemm@37f3a01e 第 1010 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L1010)

<a id="gate-6eed7ead8e9cf7e9"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L410)

<a id="gate-6d2dd05e7ba29883"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@e8ecfad7 第 1010 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L1010)

<a id="gate-39d287ed8f2fe2fc"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L410)

<a id="gate-5b0338481ae1c3e2"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@f3fde583 第 1010 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L1010)

<a id="gate-5596bb6fd7f0a398"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@df18f5e4 第 410 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L410)

<a id="gate-e7044e3f57bcf26d"></a> `FragmentC::kElements` 必须等于 `2 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@df18f5e4 第 1010 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L1010)

## mma_complex_tensor_op_fast_f32 · `MmaComplexTensorOpFastF32`

<a id="gate-32209829b066abd0"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 467 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L467)

<a id="gate-f863ec8452222508"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 467 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L467)

<a id="gate-182c9d0ecbb7e172"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 467 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L467)

<a id="gate-79f5464a73d1de25"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@df18f5e4 第 467 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L467)

<a id="gate-844fab2c71bfadaa"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cute-gemm@37f3a01e 第 502 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L502)

<a id="gate-b94a0f014c100784"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cutlass@e8ecfad7 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L502)

<a id="gate-85db32f83f3e131b"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cutlass@f3fde583 第 502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L502)

<a id="gate-ead38df60a6907ba"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cutlass@df18f5e4 第 502 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L502)

<a id="gate-106c429c86252817"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cute-gemm@37f3a01e 第 506 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L506)

<a id="gate-ba6afc7bccf2c679"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cutlass@e8ecfad7 第 506 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L506)

<a id="gate-e706cb8693f30f25"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cutlass@f3fde583 第 506 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L506)

<a id="gate-674d50185db588ab"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cutlass@df18f5e4 第 506 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L506)

<a id="gate-2fe67948b8a15ea2"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 499 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L499)

<a id="gate-4683d99f31d4772d"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 499 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L499)

<a id="gate-d0ac285d9ddd74ba"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cutlass@f3fde583 第 499 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L499)

<a id="gate-6564ce56573c5238"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cutlass@df18f5e4 第 499 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L499)

## mma_depthwise_simt_tile_iterator · `DepthwiseDirect2dConvSimtTileIterator`

<a id="gate-e57393b567c27cad"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cute-gemm@37f3a01e 第 368 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L368)

<a id="gate-e1eb2673f148fd0c"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cute-gemm@37f3a01e 第 667 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L667)

<a id="gate-256ce92c7ea06228"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@f3fde583 第 368 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L368)

<a id="gate-203203296211f8dd"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@f3fde583 第 667 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L667)

<a id="gate-c88a1df45d08541d"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cute-gemm@37f3a01e 第 382 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L382)

<a id="gate-c0f5fa1aa9c44b76"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cute-gemm@37f3a01e 第 692 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L692)

<a id="gate-81cdac41a1e3c8e8"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@f3fde583 第 382 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L382)

<a id="gate-03cf5c52356aea8a"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@f3fde583 第 692 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L692)

<a id="gate-0327d739bd307708"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 373 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L373)

<a id="gate-5efaab43053d3be5"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 673 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L673)

<a id="gate-00f3a79c4e3da3b2"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 373 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L373)

<a id="gate-84490d96ad9a44f3"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 673 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L673)

<a id="gate-ced29bda6f6ad0a2"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 372 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L372)

<a id="gate-696df782e2d2b310"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 672 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L672)

<a id="gate-bd73a7730f8e7185"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 372 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L372)

<a id="gate-85c901c37684702e"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 672 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L672)

<a id="gate-c2fec16e82d97a7a"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 374 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L374)

<a id="gate-e12ff52aea5af986"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 674 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L674)

<a id="gate-3ed64447c745564f"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 374 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L374)

<a id="gate-bcbf82d40f3e8b7d"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 674 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L674)

<a id="gate-057258a231878259"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 371 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L371)

<a id="gate-dc3641c69ae5f09f"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 671 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L671)

<a id="gate-840c287f1d70c8a7"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 371 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L371)

<a id="gate-3692d84b4ecb7612"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 671 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L671)

## mma_depthwise_simt_tile_iterator · `DepthwiseMmaSimtTileIterator`

<a id="gate-8c31ece9324988ed"></a> `Policy::LaneMmaShape::kN` 必须等于 `1`。 [cute-gemm@37f3a01e 第 159 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L159)

<a id="gate-bd5aa46f9a8aa60b"></a> `Policy::LaneMmaShape::kN` 必须等于 `1`。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L159)

## mma_from_smem · `MmaMultistageFromSharedMemory::Detail`

<a id="gate-c8ae5b49a1741705"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@e8ecfad7 第 786 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L786)

<a id="gate-643154e40d202854"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@f3fde583 第 786 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L786)

<a id="gate-7ab23b4ee84e0ef9"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@df18f5e4 第 786 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L786)

## mma_from_smem · `MmaPipelinedFromSharedMemory`

<a id="gate-d437838fdbb79f46"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L424)

<a id="gate-2a69fb03a2bfe38a"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 424 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L424)

<a id="gate-5a2178fad2571d0b"></a> `Base::kStages` 必须等于 `2`。 [cutlass@df18f5e4 第 424 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L424)

## mma_gaussian_complex_tensor_op · `::operator()`

<a id="gate-ee8e473c2b1a40b6"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cute-gemm@37f3a01e 第 280 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L280)

<a id="gate-ea7a4b9ed08e1719"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cutlass@e8ecfad7 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L280)

<a id="gate-050ba4945052881f"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cutlass@f3fde583 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L280)

<a id="gate-5d0f40a835583f26"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cute-gemm@37f3a01e 第 284 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L284)

<a id="gate-799a2d9fb2d4dd84"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cutlass@e8ecfad7 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L284)

<a id="gate-2a1b29d9a28c21bc"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cutlass@f3fde583 第 284 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L284)

## mma_gaussian_complex_tensor_op · `MmaGaussianComplexTensorOp`

<a id="gate-f9382d5221b33587"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 218 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L218)

<a id="gate-80e6e3dba369ee85"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 483 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L483)

<a id="gate-144f8ed27d29c7ce"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L218)

<a id="gate-5ef0822171f325ed"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L483)

<a id="gate-c4f85eccd64cdcd3"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L218)

<a id="gate-1018faecd7e5e908"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L483)

<a id="gate-6bc76858e32304ec"></a> `FragmentC::kElements` 必须等于 `3 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cute-gemm@37f3a01e 第 243 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L243)

<a id="gate-cc9e12d32505d154"></a> `FragmentC::kElements` 必须等于 `3 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cute-gemm@37f3a01e 第 508 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L508)

<a id="gate-70faeca11c288aa8"></a> `FragmentC::kElements` 必须等于 `3 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@e8ecfad7 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L243)

<a id="gate-b99ca54365d1074f"></a> `FragmentC::kElements` 必须等于 `3 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@e8ecfad7 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L508)

<a id="gate-f52027fc443820d0"></a> `FragmentC::kElements` 必须等于 `3 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@f3fde583 第 243 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L243)

<a id="gate-54d094df1000358e"></a> `FragmentC::kElements` 必须等于 `3 * MmaIterations::kCount * ArchMmaOperator::FragmentC::kElements`。 [cutlass@f3fde583 第 508 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L508)

## mma_layernorm_mainloop_fusion_multistage · `MmaMainloopFusionBase::MmaLayernormMainloopFusionMultistage::Detail::copy_tiles_and_advance`

<a id="gate-58343d9f20c3388f"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 358 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L358)

<a id="gate-9238b88dba1ad5ae"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 358 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L358)

<a id="gate-db272ae885206ab6"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 358 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L358)

## mma_pipelined · `MmaPipelined::advance_smem_write_stage`

<a id="gate-5ff462e317edb75a"></a> `Base::kStages` 必须等于 `2`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_pipelined.h#L137)

<a id="gate-59f464e333b6e80d"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_pipelined.h#L137)

<a id="gate-e788681d4890378e"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_pipelined.h#L137)

## mma_planar_complex_multistage · `MmaPlanarComplexMultistage::Detail::copy_tiles_and_advance`

<a id="gate-f2673c526230c7fe"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 149 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L149)

<a id="gate-e7c12a297efca571"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L149)

<a id="gate-a5752830eb41504e"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L149)

<a id="gate-64f1a8c60b57f1a3"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@df18f5e4 第 149 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L149)

## mma_simt_tile_iterator · `MmaSimtTileIterator`

<a id="gate-26749b7cf06b0504"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cute-gemm@37f3a01e 第 1718 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1718)

<a id="gate-a24eca25a37a421e"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cutlass@e8ecfad7 第 1718 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1718)

<a id="gate-6a0e680b35fedf38"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cutlass@f3fde583 第 1718 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1718)

<a id="gate-1ba71a9b3037a5a2"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cute-gemm@37f3a01e 第 1492 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1492)

<a id="gate-001a65a62c2ea877"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@e8ecfad7 第 1492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1492)

<a id="gate-18b0256ca1f345f5"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@f3fde583 第 1492 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1492)

<a id="gate-2b27eb451985fa7a"></a> 同时满足：（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）；（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kK` 整除）。 [cute-gemm@37f3a01e 第 1732 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1732)

<a id="gate-8268242f449ceef0"></a> 同时满足：（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）；（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kK` 整除）。 [cutlass@e8ecfad7 第 1732 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1732)

<a id="gate-2d8be6521c81b85c"></a> 同时满足：（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）；（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kK` 整除）。 [cutlass@f3fde583 第 1732 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1732)

<a id="gate-96c1728ed7cec38e"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kK` 整除）。 [cute-gemm@37f3a01e 第 1506 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1506)

<a id="gate-6953692658614d3e"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kK` 整除）。 [cutlass@e8ecfad7 第 1506 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1506)

<a id="gate-ec99ea7a09532e5e"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kK` 整除）。 [cutlass@f3fde583 第 1506 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1506)

<a id="gate-81bf058928934b34"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1723 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1723)

<a id="gate-ef5c0b8a7b041bfe"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1723)

<a id="gate-7dad65860f7fc24f"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1723 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1723)

<a id="gate-f8998083656c5b9a"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1497 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1497)

<a id="gate-aa9c59aa8fcabc13"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1497 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1497)

<a id="gate-20c0289f425f9063"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1497 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1497)

<a id="gate-7355b1359cb5d46e"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1724 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1724)

<a id="gate-ad0e995ffcda8522"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1724 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1724)

<a id="gate-1d479b77ca135eef"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1724 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1724)

<a id="gate-303ffd136181d5e1"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1496 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1496)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
