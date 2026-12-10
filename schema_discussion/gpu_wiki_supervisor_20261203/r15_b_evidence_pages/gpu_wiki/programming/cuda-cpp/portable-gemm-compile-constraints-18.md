# PORTABLE gemm · 编译时的形状与类型条件（18）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_simt_tile_iterator · `MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::RowMajor, Policy_>`

<a id="gate-38053c17c4fe58c5"></a> 同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [cute-gemm@37f3a01e 第 1264 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1264)

<a id="gate-514bc02ac4040149"></a> 同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [cutlass@e8ecfad7 第 1264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1264)

<a id="gate-f7032477a921c56e"></a> 同时满足：（`Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除）；（`Shape::kColumn` 可被 `Policy::WarpShape::kColumn` 整除）。 [cutlass@f3fde583 第 1264 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1264)

<a id="gate-e4e35ac828693126"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1281 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1281)

<a id="gate-f56db3b1f07d384e"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [cutlass@e8ecfad7 第 1281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1281)

<a id="gate-27ea770b83517cc0"></a> 同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [cutlass@f3fde583 第 1281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1281)

<a id="gate-3b6d97081c4d8025"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1271 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1271)

<a id="gate-30bcd6ca602d33ea"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1271)

<a id="gate-ccc55717581dd390"></a> `Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1271 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1271)

<a id="gate-fc7e655e98e181f5"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1270 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1270)

<a id="gate-928c3c369a59f963"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1270)

<a id="gate-cd50e5724dbbfe27"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1270 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1270)

<a id="gate-f356b1168fa676e8"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1273 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1273)

<a id="gate-74435833048736a0"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1273)

<a id="gate-ccd148b332b9e96b"></a> `Shape::kColumn / Policy::WarpShape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1273 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1273)

<a id="gate-c4dfda7c246793d5"></a> `Shape::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1269 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1269)

<a id="gate-c5a5fc9d5ab91f09"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 1269 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1269)

<a id="gate-8f6443714ca76217"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 1269 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1269)

<a id="gate-d76dbb192cb930e5"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1272 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1272)

<a id="gate-bf6e898928b27b24"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1272)

<a id="gate-5b7d66def7cc03f0"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1272)

<a id="gate-25fc60a664f70d8e"></a> `Shape::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 1268 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1268)

<a id="gate-1a5559e685777acc"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 1268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1268)

<a id="gate-8462f2cf61a03e03"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 1268 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1268)

## mma_singlestage · `MmaSingleStage::operator()`

<a id="gate-fed25929e15a85f8"></a> `Base::kStages` 必须等于 `1`。 [cute-gemm@37f3a01e 第 123 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_singlestage.h#L123)

<a id="gate-69427f601010ac34"></a> `Base::kStages` 必须等于 `1`。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_singlestage.h#L123)

<a id="gate-f3a74a148b7fbf7d"></a> `Base::kStages` 必须等于 `1`。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_singlestage.h#L123)

<a id="gate-f31d59ecac65fac3"></a> `Base::kStages` 必须等于 `1`。 [cutlass@df18f5e4 第 123 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_singlestage.h#L123)

## mma_softmax_mainloop_fusion_multistage · `MmaMainloopFusionBase::MmaSoftmaxMainloopFusionMultistage::Detail::copy_tiles_and_advance`

<a id="gate-e11d8682e6280560"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 293 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L293)

<a id="gate-c9b3286d79fc413f"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L293)

<a id="gate-149e798b8901fbe7"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 293 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L293)

## mma_sparse_base · `SparseMmaBase`

<a id="gate-e70c59b98225d11e"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cute-gemm@37f3a01e 第 127 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L127)

<a id="gate-dd91692d0deb75a4"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L127)

<a id="gate-94ed2dbfe922597f"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L127)

<a id="gate-5222f94c5d950766"></a> `kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 123 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L123)

<a id="gate-b4202de77eac3cf6"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L123)

<a id="gate-3d4100662abf7b79"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L123)

## mma_tensor_op_tile_access_iterator · `MmaTensorOpMultiplicandTileAccessIterator::else`

<a id="gate-40da3802650c8285"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L99)

<a id="gate-baaf85dccaae6eb8"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L99)

<a id="gate-020d5d2d0d5b7d2c"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L99)

<a id="gate-21b1d2476d9f0b33"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@df18f5e4 第 99 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L99)

## mma_tensor_op_tile_iterator · `::add_pointer_offset`

<a id="gate-3fea603ac00edc7f"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 1423 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1423)

<a id="gate-cd99d468375d5f56"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 957 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L957)

<a id="gate-4948443f0ebb7051"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 1361 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1361)

<a id="gate-442940c1945760fd"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 2243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2243)

<a id="gate-5dcb14ab5f4b4bf8"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 957 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L957)

<a id="gate-7ca12956e3fde246"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 1361 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1361)

<a id="gate-e346ef9818c4cb87"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 2243 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2243)

<a id="gate-0fa519fcac3d8e8f"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 1341 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1341)

<a id="gate-35f6fe791f868c14"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 2161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2161)

<a id="gate-3a8ed15022cf9559"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 2161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2161)

<a id="gate-9f09537be06e4e12"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 881 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L881)

<a id="gate-4e8910688467709e"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 1285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1285)

<a id="gate-8a957478e6ff36e0"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 881 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L881)

<a id="gate-ad3c0d49ab84b4c2"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 1285 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1285)

## mma_tensor_op_tile_iterator · `::operator--`

<a id="gate-ffc031d2a079d729"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 594 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L594)

<a id="gate-50ca74562940040b"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L594)

<a id="gate-b1c0d184209caad1"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 594 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L594)

<a id="gate-85fc8a452835ec94"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 515 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L515)

<a id="gate-1f77d60770030458"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 515 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L515)

<a id="gate-352a18621c166942"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 515 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L515)

## mma_tensor_op_tile_iterator · `MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`

<a id="gate-ad38277b6ec9e96d"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 2417 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2417)

<a id="gate-dd854b7b845848f5"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3246)

<a id="gate-8047d7d71a458f33"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 3246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3246)

## mma_tensor_op_tile_iterator · `MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>::Policy`

<a id="gate-a5f323a69e7fd846"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 3019 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3019)

<a id="gate-fc6c8baf3111e6af"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3848)

<a id="gate-76c24e3eec7aa7dc"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 3848 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3848)

## mma_tensor_op_tile_iterator · `MmaTensorOpMultiplicandTileIterator`

<a id="gate-118dd1e47d6d436d"></a> `kOperand` 必须等于 `Operand::kA`。 [cute-gemm@37f3a01e 第 878 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L878)

<a id="gate-39ec4dd23a01da39"></a> `kOperand` 必须等于 `Operand::kA`。 [cute-gemm@37f3a01e 第 2137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2137)

<a id="gate-4f5cf90696015294"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@e8ecfad7 第 1690 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1690)

<a id="gate-8f3938bd2f4d4d53"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@e8ecfad7 第 2966 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2966)

<a id="gate-7fd56066e6201b84"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@f3fde583 第 1690 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1690)

<a id="gate-b7cfb72910df00b7"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@f3fde583 第 2966 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2966)

<a id="gate-c3a257f80c0b2d71"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cute-gemm@37f3a01e 第 118 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L118)

<a id="gate-9c1282764349b488"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@e8ecfad7 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L118)

<a id="gate-af08263ae987a9fe"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L118)

<a id="gate-fcc08984de34b185"></a> `kOperand` 必须等于 `Operand::kB`。 [cute-gemm@37f3a01e 第 1110 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1110)

<a id="gate-bfbb5eae7f15efc1"></a> `kOperand` 必须等于 `Operand::kB`。 [cute-gemm@37f3a01e 第 1899 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1899)

<a id="gate-6033f3baabd6b0be"></a> `kOperand` 必须等于 `Operand::kB`。 [cutlass@e8ecfad7 第 1927 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1927)

<a id="gate-830492d866c34635"></a> `kOperand` 必须等于 `Operand::kB`。 [cutlass@e8ecfad7 第 2728 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2728)

<a id="gate-a0d3f3d07acd034a"></a> `kOperand` 必须等于 `Operand::kB`。 [cutlass@f3fde583 第 1927 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1927)

<a id="gate-8a4e7c6576396585"></a> `kOperand` 必须等于 `Operand::kB`。 [cutlass@f3fde583 第 2728 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2728)

## mma_tensor_op_tile_iterator · `Policy`

<a id="gate-3cdf9a17c5c035ef"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cute-gemm@37f3a01e 第 157 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L157)

<a id="gate-1522ff194ee3c85a"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L157)

<a id="gate-eae3db1ced9b86d2"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L157)

<a id="gate-c0d7fa97efb209a9"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cute-gemm@37f3a01e 第 165 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L165)

<a id="gate-0db0d9946201a98e"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L165)

<a id="gate-76c4d87982065aeb"></a> `Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L165)

<a id="gate-5fab0cfd099e16d1"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cute-gemm@37f3a01e 第 3319 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3319)

<a id="gate-82392673f53ce794"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@e8ecfad7 第 4148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4148)

<a id="gate-0902e2ac0030e630"></a> 同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [cutlass@f3fde583 第 4148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4148)

<a id="gate-ffa4512afc0234a3"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cute-gemm@37f3a01e 第 168 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L168)

<a id="gate-4dd5ac815edfc3fe"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L168)

<a id="gate-d35de6833a73d65e"></a> `Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L168)

<a id="gate-8f08048852020ea9"></a> `kOpDelta` 必须等于 `1`。 [cute-gemm@37f3a01e 第 191 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L191)

<a id="gate-b23d799e496da8da"></a> `kOpDelta` 必须等于 `1`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L191)

<a id="gate-8b7a2e9209e0c49e"></a> `kOpDelta` 必须等于 `1`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L191)

<a id="gate-060a6a5fc3413563"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 2718 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2718)

<a id="gate-847a6f173041b23b"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 3324 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3324)

<a id="gate-46cc0b602cae0069"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3547 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3547)

<a id="gate-ceb93aa7fe8696f7"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 4153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4153)

<a id="gate-6669d80d4c7c3ce1"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 3547 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3547)

<a id="gate-e82c775250703ed5"></a> `TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [cutlass@f3fde583 第 4153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4153)

## mma_tensor_op_tile_iterator · `Policy::add_pointer_offset`

<a id="gate-ad63e838115d1d2d"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cute-gemm@37f3a01e 第 1385 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1385)

<a id="gate-ef7989d1f1b87797"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 923 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L923)

<a id="gate-777ef78a2196e1f8"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 1327 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1327)

<a id="gate-bb69072d41749a29"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@e8ecfad7 第 2205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2205)

<a id="gate-7ce13e9ea1cf92ef"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 923 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L923)

<a id="gate-fa889a0f4855298a"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 1327 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1327)

<a id="gate-3975cba5e4e3f565"></a> `Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [cutlass@f3fde583 第 2205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2205)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
