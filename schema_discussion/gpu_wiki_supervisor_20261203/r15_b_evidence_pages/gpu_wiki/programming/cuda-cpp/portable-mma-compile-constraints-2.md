# PORTABLE mma · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## flash_attn_mma_share_kv_swizzle_q · `::flash_attn_mma_stages_split_q_shared_kv_swizzle_q_kernel`

<a id="gate-ca9ec337bbd1b5c3"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 146 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L146)

<a id="gate-d7fe84a6c9f46451"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 148 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L148)

<a id="gate-f8ccbb8a779bb59d"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L145)

<a id="gate-9fdc93007661ba2d"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 735 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L735)

<a id="gate-e96d0d220b8008d5"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 748 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L748)

<a id="gate-c0cb99a26a859bb2"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 843 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L843)

<a id="gate-a2414b83683a1e4b"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 873 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L873)

<a id="gate-e399659e1c4054ca"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 141 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L141)

<a id="gate-ce997a65f88a2eec"></a> 当 `条件分支 (kCanPrefetchQs2r)` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 497 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L497)

<a id="gate-e03d5b0320e013b3"></a> 当 `条件分支 (kCanPrefetchQs2r)，前项的 else 分支` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 509 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L509)

<a id="gate-375669a863bb4a61"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 578 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L578)

<a id="gate-f1b1b1c5fdc9cc3f"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 617 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L617)

<a id="gate-71d519da56f939ec"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 138 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L138)

## flash_attn_mma_share_kv_swizzle_q · `::swizzle_permuted_j`

<a id="gate-87f251fb3af38996"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L79)

<a id="gate-ed364f39378643da"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L84)

<a id="gate-80b6183480a18fea"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L78)

## flash_attn_mma_share_kv_swizzle_qk · `::flash_attn_mma_stages_split_q_shared_kv_swizzle_qk_kernel`

<a id="gate-9e6b7ea5252157d6"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 153 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L153)

<a id="gate-aa637ef44d018f2a"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L134)

<a id="gate-de34a4210ffbd210"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 137 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L137)

<a id="gate-5f9ae7c6b659acd5"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L136)

<a id="gate-582d4909347e04cd"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 144 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L144)

<a id="gate-b293577e90e7d67d"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 147 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L147)

<a id="gate-0cbf424b7024f545"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 146 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L146)

<a id="gate-6c5acc38165b3aa2"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 148 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L148)

<a id="gate-9c64bed76843606a"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L145)

<a id="gate-ca69c0146f880ca2"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 751 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L751)

<a id="gate-6845ff3550909cb1"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 764 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L764)

<a id="gate-e44f7ac5df302d57"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 859 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L859)

<a id="gate-dd0767b2c6d880f2"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 889 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L889)

<a id="gate-dbc0071a1066461d"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 141 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L141)

<a id="gate-64b381aa92fd3884"></a> 当 `条件分支 (kCanPrefetchQs2r)` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 509 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L509)

<a id="gate-22a058b53938a877"></a> 当 `条件分支 (kCanPrefetchQs2r)，前项的 else 分支` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 521 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L521)

<a id="gate-f20f4ca76b873107"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 594 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L594)

<a id="gate-cee8573bbd3f1e4d"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 633 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L633)

<a id="gate-72e1d142d3cb648b"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 138 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L138)

## flash_attn_mma_share_kv_swizzle_qk · `::swizzle_permuted_j`

<a id="gate-441d8ec7915d43a0"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L79)

<a id="gate-5761b49e29cd1fa1"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L84)

<a id="gate-b0efd28ab5006ce8"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L78)

## flash_attn_mma_share_kv_swizzle_qkv · `::flash_attn_mma_stages_split_q_shared_kv_swizzle_qkv_kernel`

<a id="gate-d71a3a9526c39e03"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 153 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L153)

<a id="gate-45e5c469f81680dc"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 134 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L134)

<a id="gate-4b0cb155230b7b05"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 137 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L137)

<a id="gate-9ce9c64140492863"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L136)

<a id="gate-a9cb3d1036f3c16f"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 144 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L144)

<a id="gate-7a0a499b4c42607a"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 147 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L147)

<a id="gate-f75b668b8be9b63b"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 146 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L146)

<a id="gate-3c594ad8e3bc6be8"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 148 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L148)

<a id="gate-af7dff299c11484a"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L145)

<a id="gate-2e3aa9e1c317bf3b"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 768 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L768)

<a id="gate-2911baeddffb3fd7"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 781 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L781)

<a id="gate-72473e754fc2c5f0"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 876 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L876)

<a id="gate-790e16072373377b"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 908 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L908)

<a id="gate-ac1cf1e50237cb34"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 141 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L141)

<a id="gate-1abada4646c80806"></a> 当 `条件分支 (kCanPrefetchQs2r)` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 517 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L517)

<a id="gate-96aef1637843c8be"></a> 当 `条件分支 (kCanPrefetchQs2r)，前项的 else 分支` 生效时，`kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 529 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L529)

<a id="gate-a5d25a0861d69ea1"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 607 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L607)

<a id="gate-3331293b953f3810"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 646 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L646)

<a id="gate-79877ff8c663f0bb"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 138 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L138)

## flash_attn_mma_share_kv_swizzle_qkv · `::swizzle_permuted_j`

<a id="gate-c5b3a1fb76b374f8"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L79)

<a id="gate-c373ccb29b1e4d03"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L84)

<a id="gate-86c9ff2503e4e070"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L78)

## flash_attn_mma_share_qkv · `::flash_attn_mma_stages_split_q_shared_qkv_kernel`

<a id="gate-dab9c551465f0d4f"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 94 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L94)

<a id="gate-e1b95f94885e9555"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 241 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L241)

<a id="gate-19a10c8cde369b3a"></a> 同时满足：（`kCanPrefetchQs2r` 必须为真）；（`kNumPrefetchQs2r` 必须大于 `1`）。 [LeetCUDA@a7d8838d 第 737 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L737)

<a id="gate-b618b86092515d23"></a> `kHeadDim` 最大为 `512`。 [LeetCUDA@a7d8838d 第 184 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L184)

<a id="gate-422c9bcf6337852f"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 185 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L185)

<a id="gate-ba97e72a2695e1f0"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 75 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L75)

<a id="gate-c00d33bab35507ed"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L78)

<a id="gate-f9ea69ed7aa5b487"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L77)

<a id="gate-fa34c2e235f9260b"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 85 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L85)

<a id="gate-dba1d6e141d9bebd"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L88)

<a id="gate-35bc47bf7ced3acd"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 87 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L87)

<a id="gate-52f9c89c0961848b"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L89)

<a id="gate-b035428c0b1b0843"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L86)

<a id="gate-1ca7a3bd7d083e90"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 595 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L595)

<a id="gate-718ae5ad8b27161f"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 608 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L608)

<a id="gate-441ef1293d7d7100"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 703 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L703)

<a id="gate-7cbef90538199d2e"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 733 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L733)

<a id="gate-68ad995fa07b510c"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 82 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L82)

<a id="gate-dd1590266e062b9d"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 370 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L370)

<a id="gate-3449d6d7fde275bd"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 438 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L438)

<a id="gate-0c728f9a299c465b"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 477 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L477)

<a id="gate-9fd36067d3759c9c"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L79)

## flash_attn_mma_share_qkv · `::launch_flash_attn_mma_stages_split_q_shared_qkv`

<a id="gate-afd46e5b728575a2"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 811 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L811)

## flash_attn_mma_share_qkv_F32F16F16F32 · `::flash_attn_mma_stages_split_q_shared_qkv_acc_f32_kernel`

<a id="gate-47fd8813c3468720"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L95)

<a id="gate-bec7d45d9cb36c71"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 242 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L242)

<a id="gate-055b5f52e805a684"></a> 同时满足：（`kCanPrefetchQs2r` 必须为真）；（`kNumPrefetchQs2r` 必须大于 `1`）。 [LeetCUDA@a7d8838d 第 746 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L746)

<a id="gate-eefd26aa65fa3624"></a> `kHeadDim` 最大为 `512`。 [LeetCUDA@a7d8838d 第 185 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L185)

<a id="gate-6af93a185c26be60"></a> `kHeadDim` 最小为 `32`。 [LeetCUDA@a7d8838d 第 186 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L186)

<a id="gate-1d5397941838257a"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 76 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L76)

<a id="gate-31b97b4363306782"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 79 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L79)

<a id="gate-f34c242e1db627d4"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L78)

<a id="gate-59df8e37db0363aa"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L86)

<a id="gate-7e2a73e74edaa74d"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L89)

<a id="gate-e462eb9915125a31"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L88)

<a id="gate-630c57b7e1336f9f"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 90 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L90)

<a id="gate-fb2ac15783da11f4"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 87 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L87)

<a id="gate-95eb232e7ce08ccb"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 602 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L602)

<a id="gate-24328b04bf19397e"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 617 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L617)

<a id="gate-9230ef55d404df67"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 712 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L712)

<a id="gate-286d4ae69ae0e718"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 742 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L742)

<a id="gate-4712ab6eb84133e9"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L83)

<a id="gate-c6c3a8d417f1e00a"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 371 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L371)

<a id="gate-dede12d7478e024a"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 441 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L441)

<a id="gate-cd0e2e14c592e417"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 480 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L480)

<a id="gate-8b4b21605b6b8ed3"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 80 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L80)

## flash_attn_mma_share_qkv_F32F16F16F32 · `::launch_flash_attn_mma_stages_split_q_shared_qkv_acc_f32`

<a id="gate-df3267f8f0ed53c6"></a> 当 `条件分支 (kStage > 1)` 生效时，`(Br / Bc)` 最小为 `2`。 [LeetCUDA@a7d8838d 第 820 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L820)

## flash_attn_mma_share_qkv_F32F16F16F32_rr · `::flash_attn_mma_stages_split_q_shared_qkv_acc_f32_rr_kernel`

<a id="gate-30306a6ff77965dc"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 96 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L96)

<a id="gate-31f2ba5e4fef62c8"></a> `kCanPrefetchQs2r` 必须为真。 [LeetCUDA@a7d8838d 第 243 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L243)

<a id="gate-d7e79a419cff6b61"></a> 同时满足：（`kCanPrefetchQs2r` 必须为真）；（`kNumPrefetchQs2r` 必须大于 `1`）。 [LeetCUDA@a7d8838d 第 733 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L733)

<a id="gate-dfb19cc52c3878cf"></a> `kHeadDim` 最大为 `512`。 [LeetCUDA@a7d8838d 第 186 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L186)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
