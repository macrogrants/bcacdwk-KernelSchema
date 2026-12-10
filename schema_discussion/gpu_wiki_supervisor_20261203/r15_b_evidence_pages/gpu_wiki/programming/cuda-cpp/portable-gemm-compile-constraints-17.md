# PORTABLE gemm · 编译时的形状与类型条件（17）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_simt_tile_iterator · `MmaSimtTileIterator`

<a id="gate-48b4f481c6b48c50"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1722 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1722)

<a id="gate-dd0159573065f263"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1496 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1496)

<a id="gate-6940a97fe42fdd11"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1722 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1722)

<a id="gate-d2d211c6db9cc8a9"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1496 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1496)

<a id="gate-14a4276147f3bcfe"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1722 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1722)

<a id="gate-a085a789c8a5d524"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1498 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1498)

<a id="gate-e76cbcdd37df5787"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1498)

<a id="gate-fbe4adc83acaecee"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1498 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1498)

<a id="gate-cefea149f0917d93"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1495 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1495)

<a id="gate-c061e08b35786f11"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1721 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1721)

<a id="gate-6a465786172760b3"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1495)

<a id="gate-4824396653022a2e"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1721 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1721)

<a id="gate-4c3b10b1b6bd35d6"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1495 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1495)

<a id="gate-d6f82c1401d68e67"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1721 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1721)

## mma_simt_tile_iterator · `MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`

<a id="gate-cdd36da6ddd96ab0"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cute-gemm@37f3a01e 第 132 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L132)

<a id="gate-e0a729cb8de6b0df"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L132)

<a id="gate-89e7a9addf96170e"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L132)

<a id="gate-cb0b8983cc7eeb71"></a> `ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [cute-gemm@37f3a01e 第 146 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L146)

<a id="gate-4967a6608c6eb72c"></a> `ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [cutlass@e8ecfad7 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L146)

<a id="gate-921977849275a935"></a> `ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L146)

<a id="gate-c3ddbdf4874428fc"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L137)

<a id="gate-eb322f4837e29c54"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L137)

<a id="gate-545dba5d9e9ea3f8"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L137)

<a id="gate-d7c2de7777ff8550"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 136 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L136)

<a id="gate-46d09aa258f1bcd7"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L136)

<a id="gate-9eb29ba3b0b00c42"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L136)

<a id="gate-e708c4ba3eee6821"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 138 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L138)

<a id="gate-26ff1ba85574d70a"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L138)

<a id="gate-534a61a3058ea186"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L138)

<a id="gate-d3ddebb8d26d2603"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 135 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L135)

<a id="gate-807bf8fbed57f95b"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L135)

<a id="gate-d095ef4c04b61ba8"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L135)

## mma_simt_tile_iterator · `MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`

<a id="gate-33ac61e078ebf763"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cute-gemm@37f3a01e 第 342 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L342)

<a id="gate-6ac3672104e7731e"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@e8ecfad7 第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L342)

<a id="gate-b808fc2d61fee318"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@f3fde583 第 342 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L342)

<a id="gate-69eb06ab738171a5"></a> `ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [cute-gemm@37f3a01e 第 356 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L356)

<a id="gate-da015eb05b0f107e"></a> `ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [cutlass@e8ecfad7 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L356)

<a id="gate-242deb1dd33d5925"></a> `ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除。 [cutlass@f3fde583 第 356 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L356)

<a id="gate-0a9855f8e580b93a"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 347 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L347)

<a id="gate-7af1fb712adb0636"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 347 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L347)

<a id="gate-ecc17630b5b433a1"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 347 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L347)

<a id="gate-e89186313dbe271c"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 346 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L346)

<a id="gate-9cb74729f1a77bce"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 346 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L346)

<a id="gate-01bb9830921466b1"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 346 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L346)

<a id="gate-011466e7057cd44d"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 348 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L348)

<a id="gate-e5d507b946e027e8"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L348)

<a id="gate-6e6c853e065dd61c"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 348 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L348)

<a id="gate-2732b058b740b07c"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 345 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L345)

<a id="gate-30aa4170070346a5"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 345 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L345)

<a id="gate-86f4d1d77f2e53b6"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 345 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L345)

## mma_simt_tile_iterator · `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`

<a id="gate-2df54000100a27c4"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cute-gemm@37f3a01e 第 805 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L805)

<a id="gate-44f0b84e11e7a235"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cutlass@e8ecfad7 第 805 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L805)

<a id="gate-17444282d1616b80"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cutlass@f3fde583 第 805 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L805)

<a id="gate-ecdc68ab7cee0cff"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cute-gemm@37f3a01e 第 819 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L819)

<a id="gate-f950ed7a1728c8c5"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@e8ecfad7 第 819 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L819)

<a id="gate-4aae4ef31949a8dc"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@f3fde583 第 819 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L819)

<a id="gate-ad8caaa90ede1e13"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 810 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L810)

<a id="gate-e1cafb9e4119defc"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 810 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L810)

<a id="gate-23a2ae0a17718205"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 810 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L810)

<a id="gate-4e89d3e161632728"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 811 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L811)

<a id="gate-663e69136d2e3f0e"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 811 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L811)

<a id="gate-b0448c5858a376c8"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 811 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L811)

<a id="gate-3321d36787ad95ad"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 809 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L809)

<a id="gate-c841c1724ddb62f7"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 809 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L809)

<a id="gate-7c20dd283af12dfc"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 809 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L809)

<a id="gate-98f3b1d1a82db424"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 808 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L808)

<a id="gate-978bb149d69cbb13"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L808)

<a id="gate-438d62bd18e9403a"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 808 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L808)

## mma_simt_tile_iterator · `MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`

<a id="gate-227386e9745da62b"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cute-gemm@37f3a01e 第 595 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L595)

<a id="gate-0139da94f1e5bc73"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cutlass@e8ecfad7 第 595 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L595)

<a id="gate-dd2da080140290ed"></a> `Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除。 [cutlass@f3fde583 第 595 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L595)

<a id="gate-5e970aa7350797a2"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cute-gemm@37f3a01e 第 609 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L609)

<a id="gate-ca7baeaa17863116"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@e8ecfad7 第 609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L609)

<a id="gate-982a14b41f96890e"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@f3fde583 第 609 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L609)

<a id="gate-220540dd27137bb9"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 600 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L600)

<a id="gate-29263d78efab231c"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 600 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L600)

<a id="gate-d92af677471a7a4d"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 600 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L600)

<a id="gate-f89382bee239f34e"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 601 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L601)

<a id="gate-346a9a26a5f1ec1d"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 601 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L601)

<a id="gate-8c8870cbe09c061a"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 601 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L601)

<a id="gate-2a63378538730a48"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 599 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L599)

<a id="gate-81be430f28f07666"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 599 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L599)

<a id="gate-cbe1085cb7b6a5f6"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 599 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L599)

<a id="gate-3e347c4be296ce1c"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 598 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L598)

<a id="gate-cfa70edfb4f57221"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L598)

<a id="gate-cc5c091ed2f18104"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 598 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L598)

## mma_simt_tile_iterator · `MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::ColumnMajor, Policy_>`

<a id="gate-51f84ffc1171e957"></a> 同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [cute-gemm@37f3a01e 第 1052 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1052)

<a id="gate-015d6b54bcd7b648"></a> 同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [cutlass@e8ecfad7 第 1052 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1052)

<a id="gate-775214d0fa9f5d13"></a> 同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [cutlass@f3fde583 第 1052 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1052)

<a id="gate-13e2cb8cb4cfab31"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1069 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1069)

<a id="gate-c25d9f23e6a1899f"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [cutlass@e8ecfad7 第 1069 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1069)

<a id="gate-e6abc455a4253f7f"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [cutlass@f3fde583 第 1069 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1069)

<a id="gate-fe0533279f91cc94"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1059 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1059)

<a id="gate-f652b16bbdd5bec3"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1059 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1059)

<a id="gate-583792279274d606"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1059 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1059)

<a id="gate-d0269ccfe8d7ba4e"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1058 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1058)

<a id="gate-5f6e36e266db4918"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1058 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1058)

<a id="gate-beb94af90ad44877"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1058 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1058)

<a id="gate-bb993a8d0e4174a6"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1061 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1061)

<a id="gate-37ce80ab040127f5"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1061 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1061)

<a id="gate-856f61f11b96ee82"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1061 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1061)

<a id="gate-246010862526e934"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1057 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1057)

<a id="gate-373bf080abeb0617"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1057 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1057)

<a id="gate-5b0299bffe111e7f"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1057 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1057)

<a id="gate-55dccf5f366ff1ee"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1060 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1060)

<a id="gate-48f1f4a947c8c15f"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1060 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1060)

<a id="gate-42268ff500355833"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1060 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1060)

<a id="gate-e0a64810861870be"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1056 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1056)

<a id="gate-2bc6617b73f71298"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1056 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1056)

<a id="gate-addf5bfb95deb7d1"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1056 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1056)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
