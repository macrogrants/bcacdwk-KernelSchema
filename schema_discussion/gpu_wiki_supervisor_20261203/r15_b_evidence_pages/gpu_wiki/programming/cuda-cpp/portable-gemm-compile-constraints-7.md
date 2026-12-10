# PORTABLE gemm · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## depthwise_fprop_pipelined · `DepthwiseFpropPipelined::operator()`

<a id="gate-206b36967cdea647"></a> `Base::kStages` 必须等于 `2`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L137)

<a id="gate-5e788d6fadaf8752"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L137)

## depthwise_mma_base · `DepthwiseDirectConvMmaBase`

<a id="gate-b02f55b72d82fb06"></a> `kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 133 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_base.h#L133)

<a id="gate-d6c4c3308de1a573"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_base.h#L133)

## depthwise_mma_core_with_lane_access_size · `DepthwiseDirectConvMmaCoreWithLaneAccessSize`

<a id="gate-cbc27af279f4b6e4"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 576 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L576)

<a id="gate-7a8b8147c106158f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 808 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L808)

<a id="gate-ac7a64678ef39e29"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 576 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L576)

<a id="gate-df9dfb18fa3e7e8b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 808 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L808)

<a id="gate-04b837ee9dfe7fb8"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 655 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L655)

<a id="gate-429276a7df309b91"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 890 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L890)

<a id="gate-6794dbe0a2c9d151"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 655 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L655)

<a id="gate-46d2f0de94ad8b2d"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 890 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L890)

<a id="gate-977c270953dc0fb5"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cute-gemm@37f3a01e 第 676 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L676)

<a id="gate-f3b490ffdde097ba"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cute-gemm@37f3a01e 第 907 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L907)

<a id="gate-0f29119f52b130ce"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@f3fde583 第 676 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L676)

<a id="gate-dd29c299f91cae07"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@f3fde583 第 907 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L907)

<a id="gate-e8a77ee6ec6944d9"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cute-gemm@37f3a01e 第 562 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L562)

<a id="gate-088095e7d8d2970b"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cute-gemm@37f3a01e 第 794 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L794)

<a id="gate-f91f0a3c015f4d97"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cutlass@f3fde583 第 562 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L562)

<a id="gate-ba1b36a2490a27bc"></a> `kLaneAccessSizeB` 必须大于 `0`。 [cutlass@f3fde583 第 794 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L794)

## depthwise_mma_core_with_lane_access_size · `DepthwiseMmaCoreWithLaneAccessSize`

<a id="gate-08665879b4122805"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 422 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L422)

<a id="gate-821812cff48c905e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 422 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L422)

<a id="gate-f6d6ca8c8abb52ec"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 453 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L453)

<a id="gate-a5aa2bd867ee2249"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 453 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L453)

<a id="gate-578a1ca520709f5d"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cute-gemm@37f3a01e 第 464 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L464)

<a id="gate-e0151020688bd2a4"></a> 同时满足：（`kPaddingM` 可被 `LaneM` 整除）；（`kPaddingN` 可被 `LaneN` 整除）。 [cutlass@f3fde583 第 464 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L464)

<a id="gate-e7b7e18429d0f289"></a> 同时满足：（`kLaneAccessSizeA` 必须大于 `0`）；（`kLaneAccessSizeB` 必须大于 `0`）。 [cute-gemm@37f3a01e 第 412 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L412)

<a id="gate-45dec58571772209"></a> 同时满足：（`kLaneAccessSizeA` 必须大于 `0`）；（`kLaneAccessSizeB` 必须大于 `0`）。 [cutlass@f3fde583 第 412 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L412)

## depthwise_mma_core_with_lane_access_size · `SimtWarpShape<25, WarpNumThreadsM>`

<a id="gate-0d27f8c1525a6015"></a> `WarpNumThreadsM` 必须等于 `1`。 [cute-gemm@37f3a01e 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L131)

<a id="gate-d1f5f55eafd50cfd"></a> `WarpNumThreadsM` 必须等于 `1`。 [cutlass@f3fde583 第 131 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L131)

## direct_convolution · `DirectConvolution`

<a id="gate-aed098bb751926ef"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cute-gemm@37f3a01e 第 270 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/direct_convolution.h#L270)

<a id="gate-150f28a2c7184e21"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@f3fde583 第 271 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/direct_convolution.h#L271)

## dispatch_policy · `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`

<a id="gate-618d107581927df3"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L129)

<a id="gate-8bab93e0363e9ea5"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@df18f5e4 第 114 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L114)

## dispatch_policy · `MainloopSm120ArrayTmaWarpSpecialized`

<a id="gate-fb03be29883e348d"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 1474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1474)

<a id="gate-32520e38c6b9beb2"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 1450 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1450)

<a id="gate-215ca100417dc7be"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 1314 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1314)

<a id="gate-5e0dfb7a67c8f2be"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 1343 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1343)

<a id="gate-c6616d015e64d03e"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@71275920 第 1343 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1343)

<a id="gate-909d74b414b2be15"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 1472 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1472)

## dispatch_policy · `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`

<a id="gate-1984c9e6f41a5533"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 1510 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1510)

<a id="gate-9d2909569daa16c9"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 1486 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1486)

<a id="gate-ef225eebf855eecb"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 1350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1350)

<a id="gate-7bf87cdeeb2c8b02"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 1379 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1379)

<a id="gate-cca710a5778419c0"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@71275920 第 1379 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1379)

<a id="gate-76209f95d31fc966"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 1508 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1508)

## dispatch_policy · `MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`

<a id="gate-e7813b8a9e83416a"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 1581 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1581)

<a id="gate-379bc06d2762b974"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 1557 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1557)

<a id="gate-83fd4ea4181d57f4"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 1421 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1421)

<a id="gate-ed2c5128ff8042e2"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 1450 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1450)

<a id="gate-4a184fde72a8e217"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@71275920 第 1450 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1450)

<a id="gate-b5a90c16082fe7e2"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`Schedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`Schedule` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 1579 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1579)

## dispatch_policy · `MainloopSm90ArrayTmaGmmaWarpSpecialized`

<a id="gate-6ed2f64eb24dad93"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”。 [cute-gemm@37f3a01e 第 241 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L241)

<a id="gate-c272960f574a9424"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 353 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L353)

<a id="gate-1f93be0c8329a868"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 353 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L353)

<a id="gate-f7b4d33e36e2e2ec"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L353)

<a id="gate-22a4c1857dc45d8a"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 353 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L353)

<a id="gate-83c39a1536aa2cb8"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@71275920 第 353 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L353)

<a id="gate-a516985c5789c74a"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 353 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L353)

<a id="gate-387a254da28d4190"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 367 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L367)

## dispatch_policy · `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockScaling`

<a id="gate-1beac397c0ea4d98"></a> `KernelSchedule`、`KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum<ScaleGranularityM, ScaleGranularityN>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 443 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L443)

## dispatch_policy · `MainloopSm90ArrayTmaGmmaWarpSpecializedFP8`

<a id="gate-57b2d311eaefcb51"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L368)

<a id="gate-3b2962ce0fc0067c"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 368 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L368)

<a id="gate-b4f7707e120016f1"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 368 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L368)

<a id="gate-41174bf2f31cb469"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 368 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L368)

<a id="gate-13603924334588ac"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@71275920 第 368 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L368)

<a id="gate-91a3e666532421e0"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 368 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L368)

<a id="gate-ddc86028b4926b67"></a> 以下任选一项：（`KernelPtrArrayTmaWarpSpecializedCooperative`、`KernelSchedule` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`KernelSchedule` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 382 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L382)

## dispatch_policy · `MainloopSm90ArrayTmaGmmaWarpSpecializedMixedInput`

<a id="gate-5894bdb8db39da35"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L408)

<a id="gate-0f39354cac4d7714"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 408 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L408)

<a id="gate-3d536dc106fa6478"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [cutlass@f3fde583 第 408 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L408)

<a id="gate-de6cea90466fbd44"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [cutlass@147f5673 第 408 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L408)

<a id="gate-a2a7e4ac56b53d94"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [cutlass@71275920 第 408 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L408)

<a id="gate-447833cdf15a6902"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 408 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L408)

<a id="gate-32b1e387ad1b353c"></a> 以下任选一项：（`Schedule`、`KernelPtrArrayTmaWarpSpecializedCooperative` 必须满足“类型相同”）；（`Schedule`、`KernelPtrArrayTmaWarpSpecializedPingpong` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 422 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L422)

## dispatch_policy · `MainloopSm90TmaGmmaRmemAWarpSpecialized`

<a id="gate-1dac435e0accf0b2"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L187)

<a id="gate-2302acf216c5b0a0"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L284)

<a id="gate-36615ae723ff8051"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 284 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L284)

<a id="gate-3dc0440357b8dd47"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@f3fde583 第 284 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L284)

<a id="gate-8a5ef972033898df"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@147f5673 第 284 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L284)

<a id="gate-1c30461f5b446923"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@71275920 第 284 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L284)

<a id="gate-ac0a2ec1bc595f6c"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 284 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L284)

<a id="gate-a58e96836fa37117"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 289 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L289)

## dispatch_policy · `MainloopSm90TmaGmmaRmemAWarpSpecializedMixedInput`

<a id="gate-2c7a2a5291f1c634"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L302)

<a id="gate-11a6f50bc1f14403"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 302 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L302)

<a id="gate-29ef64f356632f6b"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L302)

<a id="gate-5038760322df5dd4"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@147f5673 第 302 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L302)

<a id="gate-ffa783082768e05d"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@71275920 第 302 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L302)

<a id="gate-60570058fc129c46"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 302 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L302)

<a id="gate-95aef5ace7a30689"></a> 以下任选一项：（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 307 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L307)

## dispatch_policy · `MainloopSm90TmaGmmaWarpSpecializedBlockScalingFP8`

<a id="gate-d85c6847de32283d"></a> `KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<ScaleGranularityM, ScaleGranularityN, ScalePromotionInterval>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 350 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L350)

## dispatch_policy · `MainloopSm90TmaGmmaWarpSpecializedBlockwiseFP8`

<a id="gate-084c6887d98335fc"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8Blockwise` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpongFP8Blockwise` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L335)

<a id="gate-82a52eb26caf8f4a"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8Blockwise` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpongFP8Blockwise` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 335 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L335)

<a id="gate-957100ec286bf07d"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8Blockwise` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpongFP8Blockwise` 必须满足“类型相同”）。 [cutlass@f3fde583 第 335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L335)

<a id="gate-a36057f13c3ee78c"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8Blockwise` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpongFP8Blockwise` 必须满足“类型相同”）。 [cutlass@147f5673 第 335 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L335)

<a id="gate-8876c5b7c2a6975a"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8Blockwise` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpongFP8Blockwise` 必须满足“类型相同”）。 [cutlass@71275920 第 335 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L335)

<a id="gate-88413c74a36d84f6"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecializedCooperativeFP8Blockwise` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpongFP8Blockwise` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 335 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L335)

## dispatch_policy · `MainloopSm90TmaGmmaWarpSpecializedFP8`

<a id="gate-8ad9e71edbd11f22"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 223 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L223)

<a id="gate-e7dd8787c28869d2"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L318)

<a id="gate-1e384b1c4c05b518"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 318 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L318)

<a id="gate-7684c709686a0bcc"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@f3fde583 第 318 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L318)

<a id="gate-501ecb472114109d"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@147f5673 第 318 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L318)

<a id="gate-254979d5d989815b"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@71275920 第 318 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L318)

<a id="gate-9d2d2a599a6b305d"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 318 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L318)

<a id="gate-b12d253e82e42ab9"></a> 以下任选一项：（`KernelSchedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”）；（`KernelSchedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 323 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/dispatch_policy.hpp#L323)

## dispatch_policy · `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`

<a id="gate-73f9759f30f09b7d"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L80)

<a id="gate-02f2a9863174ca66"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L80)

## dist_gemm_base_schedule · `BaseSchedule`

<a id="gate-efc004bc840eb9de"></a> `NumBuffersA` 必须大于 `0 ^ NumBuffersB > 0 ^ NumBuffersC > 0 ^ NumBuffersD > 0`。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L124)

<a id="gate-c95aeaee5c467eca"></a> `NumBuffersA` 必须大于 `0 ^ NumBuffersB > 0 ^ NumBuffersC > 0 ^ NumBuffersD > 0`。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L124)

<a id="gate-d5c92d6d254ee6d8"></a> 同时满足：（`TP` 必须满足编译期静态形状或布局条件）；（`TP` 必须满足整型条件）；（`rank(TP{})` 必须等于 `1`）；（`depth(TP{})` 必须等于 `0`）。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L84)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
