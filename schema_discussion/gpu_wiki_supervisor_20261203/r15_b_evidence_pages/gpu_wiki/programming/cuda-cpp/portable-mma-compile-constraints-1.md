# PORTABLE mma · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## b2b_mma_multistage · `B2bMmaMultistage::Detail::copy_tiles_and_advance_0`

<a id="gate-35480f196a61ad1e"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L204)

<a id="gate-dd4fb7d45cf5b624"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@71275920 第 204 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L204)

<a id="gate-1383a22a240ff0f5"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L207)

<a id="gate-477b699f568f8889"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@71275920 第 207 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L207)

## b2b_mma_multistage_smem_accumulator · `B2bMmaMultistageSmemAccumulator::Detail::copy_tiles_and_advance_0`

<a id="gate-a52cc98809c2ed5b"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L210)

<a id="gate-392f3adfdbab39db"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@71275920 第 210 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L210)

<a id="gate-6d5472e3c78a015b"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L213)

<a id="gate-ebf54eaec60c71d0"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L213)

## b2b_mma_pipelined · `B2bMmaPipelined::operator()`

<a id="gate-ae6c05717cadcf9d"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L207)

<a id="gate-dfd3ddc1d89d835c"></a> `Base::kStages` 必须等于 `2`。 [cutlass@71275920 第 207 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L207)

## b2b_mma_pipelined_smem_accumulator · `B2bMmaPipelinedSmemAccumulator::operator()`

<a id="gate-b813853f7011af7f"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L204)

<a id="gate-8c1aa41135d8f912"></a> `Base::kStages` 必须等于 `2`。 [cutlass@71275920 第 204 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L204)

## default_b2b_mma · `DefaultB2bMma`

<a id="gate-01330bc1e3a0ede7"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L394)

<a id="gate-0b2c5429d7a172f4"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@71275920 第 394 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L394)

<a id="gate-cac98ca05bfe1b5c"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L397)

<a id="gate-f24db52828aa5a1c"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@71275920 第 397 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma.h#L397)

## default_b2b_mma_smem_accumulator · `DefaultB2bMma`

<a id="gate-6ae92699ba30c513"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@e8ecfad7 第 381 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L381)

<a id="gate-de3b944ea5084e48"></a> `kAlignmentA` 必须等于 `128 / sizeof_bits<ElementA>::value`。 [cutlass@71275920 第 381 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L381)

<a id="gate-a6205b6675f050a1"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@e8ecfad7 第 384 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L384)

<a id="gate-88380f982bbe4228"></a> `kAlignmentB` 必须等于 `128 / sizeof_bits<ElementB>::value`。 [cutlass@71275920 第 384 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/13_two_tensor_op_fusion/threadblock/default_b2b_mma_smem_accumulator.h#L384)

## depthwise_mma_base · `DepthwiseDirectConvMmaBase`

<a id="gate-3d2300950c9f9b25"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_base.h#L133)

<a id="gate-9dced145d307230f"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@71275920 第 133 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_base.h#L133)

## depthwise_mma_core_with_lane_access_size · `DepthwiseDirectConvMmaCoreWithLaneAccessSize`

<a id="gate-3be04bbf9a52c034"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 576 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L576)

<a id="gate-9aeb5c92d4fe6c6a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L808)

<a id="gate-ae797e52ec2311ea"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@71275920 第 576 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L576)

<a id="gate-e5364b2f354ea1fb"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@71275920 第 808 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L808)

<a id="gate-051dd760bc342780"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L655)

<a id="gate-39b1658f23808384"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 890 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L890)

<a id="gate-4c5d70c1545f3186"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@71275920 第 655 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L655)

<a id="gate-09d26a21b63b9f68"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@71275920 第 890 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L890)

<a id="gate-470e54609caf09ee"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@e8ecfad7 第 676 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L676)

<a id="gate-eb797090ccd486cb"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@e8ecfad7 第 907 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L907)

<a id="gate-62c026731527f69c"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@71275920 第 676 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L676)

<a id="gate-213b32d5dd7d5cae"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@71275920 第 907 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L907)

<a id="gate-b9f4a93c2896dbf5"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cutlass@e8ecfad7 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L562)

<a id="gate-2b714ebd680bde91"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cutlass@e8ecfad7 第 794 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L794)

<a id="gate-7b430098106ab50a"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cutlass@71275920 第 562 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L562)

<a id="gate-321cfc0365245686"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cutlass@71275920 第 794 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L794)

## depthwise_mma_core_with_lane_access_size · `DepthwiseMmaCoreWithLaneAccessSize`

<a id="gate-0095215192db71aa"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 422 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L422)

<a id="gate-1f4c5513befd65f1"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@71275920 第 422 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L422)

<a id="gate-44b904e5cfcbf8e6"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L453)

<a id="gate-0aa15a807e245806"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@71275920 第 453 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L453)

<a id="gate-ebf78e5187e893a5"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@e8ecfad7 第 464 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L464)

<a id="gate-756b481b48230855"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@71275920 第 464 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L464)

<a id="gate-c1661d40a3a2bd72"></a> 同时满足：（`kLaneAccessSizeA` 必须大于 `0`）；（`kLaneAccessSizeB` 必须大于 `0`）。 [cutlass@e8ecfad7 第 412 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L412)

<a id="gate-e3b0f5bfb3b54141"></a> 同时满足：（`kLaneAccessSizeA` 必须大于 `0`）；（`kLaneAccessSizeB` 必须大于 `0`）。 [cutlass@71275920 第 412 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L412)

## depthwise_mma_core_with_lane_access_size · `SimtWarpShape<25, WarpNumThreadsM>`

<a id="gate-0a94d527863ad942"></a> `WarpNumThreadsM` 必须等于 `1`。 [cutlass@e8ecfad7 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L131)

<a id="gate-a955c73cc8b18075"></a> `WarpNumThreadsM` 必须等于 `1`。 [cutlass@71275920 第 131 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L131)

## flash_attn_mma_share_kv · `::flash_attn_mma_stages_split_q_shared_kv_kernel`

<a id="gate-15f8a9aa7ae7cf21"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 94 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L94)

<a id="gate-1af5afbf43970605"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 75 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L75)

<a id="gate-863ff14207351007"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L78)

<a id="gate-1c86332031835584"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L77)

<a id="gate-10ad8c97287ded79"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 85 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L85)

<a id="gate-03f174d929a6b15b"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L88)

<a id="gate-cf661020ac271e30"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 87 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L87)

<a id="gate-7d9fb864bbeabe64"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L89)

<a id="gate-8112ccafeb99e585"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L86)

<a id="gate-5a3ae828d874bcf1"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 660 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L660)

<a id="gate-00fd48025358e0de"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 673 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L673)

<a id="gate-ccb0b00bb364b967"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 768 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L768)

<a id="gate-89f50c27376f1101"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 798 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L798)

<a id="gate-ad1096d17aed67a4"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 82 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L82)

<a id="gate-99a0f4293021f299"></a> 当 `条件分支 (kCanPrefetchQs2r)` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 422 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L422)

<a id="gate-0cc25c1d4966f02b"></a> 当 `条件分支 (kCanPrefetchQs2r)，前项的 else 分支` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 434 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L434)

<a id="gate-68fa13863fee2ea6"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 503 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L503)

<a id="gate-b83d0ef9929ca5d3"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 542 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L542)

<a id="gate-64b4885f8cba3745"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L79)

## flash_attn_mma_share_kv_F32F16F16F32 · `::flash_attn_mma_stages_split_q_shared_kv_acc_f32_kernel`

<a id="gate-619e77757b47191c"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L95)

<a id="gate-e235004d4d9375b4"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 76 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L76)

<a id="gate-ea519f8dbbda50c8"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L79)

<a id="gate-7abc8b04a39bc2ee"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L78)

<a id="gate-035201979a228255"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L86)

<a id="gate-f51d5d5b8363eec5"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L89)

<a id="gate-3d94c329ee395e3d"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L88)

<a id="gate-11a3453a683ca54b"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 90 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L90)

<a id="gate-635a0c33f910d4d5"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 87 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L87)

<a id="gate-63d6a4f4f56dd1f8"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 668 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L668)

<a id="gate-fb593efb98c56c87"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 683 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L683)

<a id="gate-ee958c44668b55d9"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 780 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L780)

<a id="gate-32e9a1b8b2a8069d"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 810 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L810)

<a id="gate-d5db9c772cf9b647"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L83)

<a id="gate-016b380cbe764e9b"></a> 当 `条件分支 (kCanPrefetchQs2r)` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 423 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L423)

<a id="gate-febf783c4aa1fb41"></a> 当 `条件分支 (kCanPrefetchQs2r)，前项的 else 分支` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 437 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L437)

<a id="gate-ec0f585591c0cb67"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 508 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L508)

<a id="gate-6a677decf0476dfb"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 547 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L547)

<a id="gate-ed29a7e5e2071de0"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 80 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L80)

## flash_attn_mma_share_kv_F32F16F16F32_rr · `::flash_attn_mma_stages_split_q_shared_kv_acc_f32_rr_kernel`

<a id="gate-bca94f030b7ff3ca"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L95)

<a id="gate-b2770c55fc4e6e28"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 76 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L76)

<a id="gate-c5725a7c601a3b10"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L79)

<a id="gate-cc4565f5daf51e92"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L78)

<a id="gate-de6e549460486b4c"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L86)

<a id="gate-74d21e34b1218a36"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L89)

<a id="gate-2edda9396e96d9d2"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L88)

<a id="gate-f9595fb248711493"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 90 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L90)

<a id="gate-f793861f24bd5fae"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 87 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L87)

<a id="gate-9b75ee8ce23d1781"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 635 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L635)

<a id="gate-ad536666104c561e"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 765 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L765)

<a id="gate-aa5f619a1a441e9b"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 795 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L795)

<a id="gate-94e565a15757281a"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L83)

<a id="gate-b218af4283dd0d6f"></a> 当 `条件分支 (kCanPrefetchQs2r)` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 423 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L423)

<a id="gate-6bd675f65e032b9a"></a> 当 `条件分支 (kCanPrefetchQs2r)，前项的 else 分支` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 437 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L437)

<a id="gate-1051e012d824be1d"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 508 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L508)

<a id="gate-5c73371b01aacefa"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 547 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L547)

<a id="gate-31bee003036a69e8"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 80 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L80)

## flash_attn_mma_share_kv_swizzle_q · `::flash_attn_mma_stages_split_q_shared_kv_swizzle_q_kernel`

<a id="gate-8da833a4085a398c"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 153 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L153)

<a id="gate-17d779d2991fbbc3"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L134)

<a id="gate-194b8dfe4618ccd8"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 137 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L137)

<a id="gate-7d438c935bf18155"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L136)

<a id="gate-7422afc732cd36b0"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 144 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L144)

<a id="gate-5e8a221399ef8cb7"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 147 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L147)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
