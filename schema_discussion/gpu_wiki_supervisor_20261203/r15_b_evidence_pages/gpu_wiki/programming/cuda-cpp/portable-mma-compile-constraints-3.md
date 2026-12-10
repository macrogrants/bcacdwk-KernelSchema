# PORTABLE mma · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## flash_attn_mma_share_qkv_F32F16F16F32_rr · `::flash_attn_mma_stages_split_q_shared_qkv_acc_f32_rr_kernel`

<a id="gate-87b3c19c31373f94"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 187 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L187)

<a id="gate-26f3bf9fd1eee568"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L77)

<a id="gate-d85f1eb5a1fd5bb6"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 80 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L80)

<a id="gate-1298686465fea4cd"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L79)

<a id="gate-0e1e0728c82b2416"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 87 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L87)

<a id="gate-0555c068894440d2"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 90 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L90)

<a id="gate-019d39f798a8df5a"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L89)

<a id="gate-828e683949c3dde9"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 91 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L91)

<a id="gate-eaee82f86e7d7c17"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L88)

<a id="gate-24ce86011ffab5da"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 569 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L569)

<a id="gate-7c66f9031ead1d09"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 699 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L699)

<a id="gate-6c78cad46d9e232a"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 729 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L729)

<a id="gate-8fc55c0475b35d84"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L84)

<a id="gate-06cc319a7b3ecaca"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 372 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L372)

<a id="gate-070fc03f16006908"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 442 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L442)

<a id="gate-216f321bee1caa12"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 481 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L481)

<a id="gate-f83784b73702396c"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 81 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L81)

## flash_attn_mma_share_qkv_F32F16F16F32_rr · `::launch_flash_attn_mma_stages_split_q_shared_qkv_acc_f32_rr`

<a id="gate-bd636b878bebef15"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 805 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L805)

## flash_attn_mma_share_qkv_Os2g · `::flash_attn_mma_stages_split_q_shared_qkv_Os2g_kernel`

<a id="gate-9c98594bb98dcf44"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 90 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L90)

<a id="gate-18222639c0d860d8"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 235 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L235)

<a id="gate-dab211470730506f"></a> `kHeadDim` 最大为 `256`。 [LeetCUDA@a7d8838d 第 180 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L180)

<a id="gate-8b0a2e24687a96de"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 181 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L181)

<a id="gate-1047f3691b7b6995"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 72 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L72)

<a id="gate-324de51969f27ca4"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 75 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L75)

<a id="gate-8348ec5e0d770618"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 74 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L74)

<a id="gate-9a6e056bcc8ba1bc"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L84)

<a id="gate-e76899bd86865570"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L83)

<a id="gate-ffb5797f619d91b4"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 85 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L85)

<a id="gate-b7d5439e55fb034d"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 82 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L82)

<a id="gate-b1911bce0791e581"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L79)

<a id="gate-ca811d4ad0a736a9"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 76 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L76)

## flash_attn_mma_share_qkv_Os2g · `::launch_flash_attn_mma_stages_split_q_shared_qkv_Os2g`

<a id="gate-fffec296b3e178cd"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 797 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L797)

## flash_attn_mma_share_qkv_swizzle_q · `::flash_attn_mma_stages_split_q_shared_qkv_swizzle_q_kernel`

<a id="gate-f4217dc80a6c074b"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 153 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L153)

<a id="gate-5ee4ef8bb645241b"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 304 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L304)

<a id="gate-555b1b6f1ac802ad"></a> 同时满足：（`kCanPrefetchQs2r` 必须为真）；（`kNumPrefetchQs2r` 必须大于 `1`）。 [LeetCUDA@a7d8838d 第 801 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L801)

<a id="gate-728d3c618ff0ae92"></a> `kHeadDim` 最大为 `512`。 [LeetCUDA@a7d8838d 第 243 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L243)

<a id="gate-ff9231b4f5b11d61"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 244 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L244)

<a id="gate-f8f510fbb54ae206"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L134)

<a id="gate-aefa7a63848c72fa"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 137 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L137)

<a id="gate-44ef70b3e0a04958"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L136)

<a id="gate-5e88873f3fa6c6d3"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 144 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L144)

<a id="gate-37731a884ec2308a"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 147 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L147)

<a id="gate-715807982c00e921"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 146 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L146)

<a id="gate-eecb32e96072c3d3"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 148 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L148)

<a id="gate-44d520ce39c16915"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L145)

<a id="gate-c70fe75974e0a553"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 659 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L659)

<a id="gate-a64a5c353db8dfcc"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 672 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L672)

<a id="gate-eb17fdd9a4a488f8"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 767 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L767)

<a id="gate-92c71c375e37f753"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 797 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L797)

<a id="gate-87b7ab6ebb7af268"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 141 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L141)

<a id="gate-feb48dcaf8968e91"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 434 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L434)

<a id="gate-d39af596836bd32c"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 502 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L502)

<a id="gate-ffd47e42afec8620"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 541 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L541)

<a id="gate-ec6419beb9f3f7f4"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 138 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L138)

## flash_attn_mma_share_qkv_swizzle_q · `::launch_flash_attn_mma_stages_split_q_shared_qkv_swizzle_q`

<a id="gate-5d41a2abd3a131d0"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 874 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L874)

## flash_attn_mma_share_qkv_swizzle_q · `::swizzle_permuted_j`

<a id="gate-57ff3eacc15241ef"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L79)

<a id="gate-bdb63949da0f2038"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L84)

<a id="gate-243472119782a40c"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L78)

## flash_attn_mma_share_qkv_swizzle_qk · `::flash_attn_mma_stages_split_q_shared_qkv_swizzle_qk_kernel`

<a id="gate-4054587fd8b54b2f"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 153 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L153)

<a id="gate-bf733d04c4768dd2"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 305 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L305)

<a id="gate-dacdfe5064c98968"></a> 同时满足：（`kCanPrefetchQs2r` 必须为真）；（`kNumPrefetchQs2r` 必须大于 `1`）。 [LeetCUDA@a7d8838d 第 815 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L815)

<a id="gate-18a19e9dc96b0bf1"></a> `kHeadDim` 最大为 `512`。 [LeetCUDA@a7d8838d 第 244 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L244)

<a id="gate-8d4646ff702fffac"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 245 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L245)

<a id="gate-92ae1dae26de71bd"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L134)

<a id="gate-36d77ee96bee2f07"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 137 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L137)

<a id="gate-7a61b9a9bf2cda23"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L136)

<a id="gate-886f02279ab3c603"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 144 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L144)

<a id="gate-40561cfdcbfd0b24"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 147 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L147)

<a id="gate-19525d77d16263b8"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 146 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L146)

<a id="gate-970afc1ee6ee172b"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 148 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L148)

<a id="gate-d70f24bc6a137f9e"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L145)

<a id="gate-235fe351a0897f46"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 673 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L673)

<a id="gate-d1c0df786cf3f95c"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 686 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L686)

<a id="gate-8871b4f37238ffc4"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 781 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L781)

<a id="gate-445f36f73e73c70b"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 811 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L811)

<a id="gate-68e5e2090032a880"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 141 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L141)

<a id="gate-74f2e0feda23618b"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 444 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L444)

<a id="gate-faacae1640e591e8"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 516 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L516)

<a id="gate-3dd0a7ebf80cec92"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 555 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L555)

<a id="gate-705d4667092bed0f"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 138 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L138)

## flash_attn_mma_share_qkv_swizzle_qk · `::launch_flash_attn_mma_stages_split_q_shared_qkv_swizzle_qk`

<a id="gate-c8b4c81dc0abe3c0"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 888 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L888)

## flash_attn_mma_share_qkv_swizzle_qk · `::swizzle_permuted_j`

<a id="gate-b98822a56f11ab59"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L79)

<a id="gate-c472a8b0133280c3"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L84)

<a id="gate-fc185697d2be7d9f"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L78)

## flash_attn_mma_share_qkv_swizzle_qkv · `::flash_attn_mma_stages_split_q_shared_qkv_swizzle_qkv_kernel`

<a id="gate-73f79efccf8164b8"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 151 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L151)

<a id="gate-b0679e66babe1942"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 306 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L306)

<a id="gate-434111e290d7e86d"></a> 同时满足：（`kCanPrefetchQs2r` 必须为真）；（`kNumPrefetchQs2r` 必须大于 `1`）。 [LeetCUDA@a7d8838d 第 827 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L827)

<a id="gate-0e6beea0eb1f21b3"></a> `kHeadDim` 最大为 `512`。 [LeetCUDA@a7d8838d 第 245 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L245)

<a id="gate-747b4fbeeb4529a6"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 246 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L246)

<a id="gate-ed4bbb200e94aeef"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 132 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L132)

<a id="gate-f28d1a78bcbd460b"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 135 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L135)

<a id="gate-b947422e05d404c7"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L134)

<a id="gate-e1193d4d50ef55cb"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 142 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L142)

<a id="gate-c6362cb25d42a8fd"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L145)

<a id="gate-499fb65f3e5a9154"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 144 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L144)

<a id="gate-83d2dbcf497bd42c"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 146 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L146)

<a id="gate-ff0c85a5f61a3b80"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 143 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L143)

<a id="gate-328b37be8ceeb5ea"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 685 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L685)

<a id="gate-7c542a2f768dbcf8"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 698 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L698)

<a id="gate-cbbcde6fd9a3cccb"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 793 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L793)

<a id="gate-939e053a0ec4abd7"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 823 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L823)

<a id="gate-9cb75db04bb035cb"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 139 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L139)

<a id="gate-705c914fc5499e64"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 450 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L450)

<a id="gate-e072bfcf9c35e9ce"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 527 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L527)

<a id="gate-883db4ff5430bcb7"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 566 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L566)

<a id="gate-9eb96792011717d9"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L136)

## flash_attn_mma_share_qkv_swizzle_qkv · `::launch_flash_attn_mma_stages_split_q_shared_qkv_swizzle_qkv`

<a id="gate-60e162aa5bfdcbd6"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 900 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L900)

## flash_attn_mma_share_qkv_swizzle_qkv · `::swizzle_permuted_j`

<a id="gate-2ce1d89ace33699d"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L79)

<a id="gate-18545a3d98a6593e"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L84)

<a id="gate-02e2fd4c1a7e861d"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L78)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
