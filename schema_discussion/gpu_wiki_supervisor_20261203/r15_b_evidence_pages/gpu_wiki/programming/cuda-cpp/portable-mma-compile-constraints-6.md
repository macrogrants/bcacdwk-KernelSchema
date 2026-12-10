# PORTABLE mma · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32 · `::flash_attn_mma_stages_split_q_tiling_qkv_acc_f32_swizzle_q_kernel`

<a id="gate-7782fe612274b9d2"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 517 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L517)

<a id="gate-811433c508e879e3"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 556 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L556)

<a id="gate-0ae8c778d6a5d6c1"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 189 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L189)

## flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32 · `::swizzle_permuted_j`

<a id="gate-737626d167ed4e4a"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L78)

<a id="gate-0fc200cc39289ba0"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L83)

<a id="gate-499dc82b91c37125"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L77)

## flash_attn_mma_tiling_qkv_swizzle_qk · `::flash_attn_mma_stages_split_q_tiling_qkv_swizzle_qk_kernel`

<a id="gate-70a18040f0ae3ea6"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 236 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L236)

<a id="gate-9f48d692837d11ef"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 217 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L217)

<a id="gate-36d0a14323fcb3f7"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 220 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L220)

<a id="gate-e028e22f94e4b693"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 219 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L219)

<a id="gate-464cadf32a7a0e10"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 227 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L227)

<a id="gate-31238b07c4294714"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 230 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L230)

<a id="gate-ec169e7cd26c66f2"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 229 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L229)

<a id="gate-800d51bbc5175aaa"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 231 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L231)

<a id="gate-e3af75c6d0e98b16"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 228 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L228)

<a id="gate-0b39193dbb4e2fdc"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 634 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L634)

<a id="gate-fa0b1ce1b69fba62"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 680 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L680)

<a id="gate-dd73e1b1c00fa819"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 872 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L872)

<a id="gate-3ebec34dbb2d5e8c"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 902 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L902)

<a id="gate-40175fcb895821c6"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 224 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L224)

<a id="gate-1843728299e2e15f"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 479 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L479)

<a id="gate-0d784d3b6d79ad4e"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 518 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L518)

<a id="gate-fc9ef243e3531af9"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 550 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L550)

<a id="gate-c54d5a3242a48683"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 589 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L589)

<a id="gate-6e396677d80e92c9"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 221 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L221)

## flash_attn_mma_tiling_qkv_swizzle_qk · `::swizzle_permuted_j`

<a id="gate-bc1513a9ee83934c"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L78)

<a id="gate-59561b805c91315c"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L83)

<a id="gate-090ac7c740bec7eb"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L77)

## flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32 · `::flash_attn_mma_stages_split_q_tiling_qkv_acc_f32_swizzle_qk_kernel`

<a id="gate-33d35aa47ec0b38c"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 204 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L204)

<a id="gate-f5752a51f7ec2848"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 185 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L185)

<a id="gate-2106f269ea6c4fcc"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 188 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L188)

<a id="gate-2dc8e88d4d361775"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 187 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L187)

<a id="gate-4d687bc143af1ccc"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 195 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L195)

<a id="gate-f3d27ccc341e315a"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 198 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L198)

<a id="gate-e0680d02b1510c30"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 197 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L197)

<a id="gate-56ea8c873e480621"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 199 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L199)

<a id="gate-f345f844806b3852"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 196 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L196)

<a id="gate-f5be0bd35dc20b27"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 607 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L607)

<a id="gate-c5de975e3f1dc028"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 653 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L653)

<a id="gate-af388010de05cfd6"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 847 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L847)

<a id="gate-c0a7382beeb15eff"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 877 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L877)

<a id="gate-b6fa43074473e569"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 192 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L192)

<a id="gate-837f92ba55a0a608"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 447 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L447)

<a id="gate-9d70a65bdd4f8516"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 486 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L486)

<a id="gate-3627421624f16a64"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 520 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L520)

<a id="gate-f0d9df3e1927ad8c"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 559 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L559)

<a id="gate-e53b6874d88fb74e"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 189 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L189)

## flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32 · `::swizzle_permuted_j`

<a id="gate-dc61efef9f8ae849"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L78)

<a id="gate-f71eafe3267832e4"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L83)

<a id="gate-e7016f3dc5c37740"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L77)

## flash_attn_mma_tiling_qkv_swizzle_qkv · `::flash_attn_mma_stages_split_q_tiling_qkv_swizzle_qkv_kernel`

<a id="gate-b301b9d5bfc6087c"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 234 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L234)

<a id="gate-6afdc51d654a364d"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 215 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L215)

<a id="gate-00abdd58e13f5ab7"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 218 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L218)

<a id="gate-b05b8e3c251ce223"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 217 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L217)

<a id="gate-7b0b7f69007581b2"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 225 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L225)

<a id="gate-42c10d42a7884a6d"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 228 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L228)

<a id="gate-8c7712badb57ca8f"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 227 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L227)

<a id="gate-7bcf4fc96a65c9ea"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 229 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L229)

<a id="gate-863f0977b72fef54"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 226 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L226)

<a id="gate-0d8387303f06c319"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 632 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L632)

<a id="gate-b33046aa3ae67a54"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 679 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L679)

<a id="gate-9702865b3bdc6071"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 873 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L873)

<a id="gate-84b91297b82654c0"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 903 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L903)

<a id="gate-b9732df9403a6d5c"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 222 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L222)

<a id="gate-4d2cc203d2913888"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 477 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L477)

<a id="gate-4628d33361cb720c"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 516 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L516)

<a id="gate-f1297a4502e3171b"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 548 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L548)

<a id="gate-1fac8c780814718e"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 587 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L587)

<a id="gate-02c95949111471db"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 219 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L219)

## flash_attn_mma_tiling_qkv_swizzle_qkv · `::swizzle_permuted_j`

<a id="gate-05c027c4a7bbc2aa"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L78)

<a id="gate-87642aa5709890b3"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L83)

<a id="gate-c51484bcaac5016d"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L77)

## flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32 · `::flash_attn_mma_stages_split_q_tiling_qkv_acc_f32_swizzle_qkv_kernel`

<a id="gate-15efea272ef2d30d"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 234 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L234)

<a id="gate-bb237adcfa302004"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 215 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L215)

<a id="gate-486635755a824950"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 218 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L218)

<a id="gate-14c1fbdc2ffacc7a"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 217 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L217)

<a id="gate-a4e8c17809bfdb16"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 225 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L225)

<a id="gate-b0be404cc1dc3b4e"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 228 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L228)

<a id="gate-0973090648b35ce9"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 227 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L227)

<a id="gate-d5903b76e863279b"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 229 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L229)

<a id="gate-3aa0dfb4a16053dd"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 226 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L226)

<a id="gate-7a01e9ea7ef862de"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 637 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L637)

<a id="gate-46883bfd14c5493d"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 684 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L684)

<a id="gate-f1362314128b558e"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 880 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L880)

<a id="gate-bcbea5393d5e4aa1"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 910 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L910)

<a id="gate-f7a4e76244b8f9e2"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 222 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L222)

<a id="gate-4d9268face7b6775"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 477 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L477)

<a id="gate-87d43da365ad5cce"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 516 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L516)

<a id="gate-579077a589899f40"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 550 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L550)

<a id="gate-1ad4b72f0d805ac6"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 589 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L589)

<a id="gate-7ebd318658de159f"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 219 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L219)

## flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32 · `::swizzle_permuted_j`

<a id="gate-1c9990c2d1f57950"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 78 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L78)

<a id="gate-1a0fd1d38a797011"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L83)

<a id="gate-a7a39dc670ba0348"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L77)

## gmma · `::getSwizzleMode`

<a id="gate-eca0b5a6a4897536"></a> 当 `条件分支 (rowBytes % 128 == 0)，前项的 else 分支，条件分支 (rowBytes == 64)，前项的 else 分支` 生效时，`rowBytes` 必须等于 `32`。 [flashinfer@0cb2bc9b 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/gmma.cuh#L144)

## gmma · `MatDesc`

<a id="gate-7e7e2bc247e481df"></a> `MatDesc 的字节数` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/gmma.cuh#L63)

## gmma · `MatDesc::raw`

<a id="gate-0ca07dc6596d5e8c"></a> `MatDesc 的字节数` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 54 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/gmma.cuh#L54)

## mma · `::m16k16_rowsum_f16f16f32`

<a id="gate-caae0897720248ec"></a> 当 `编译分支 FLASHINFER_MMA_CUH_` 生效时，`DType 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 523 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L523)

## mma · `::m16k32_rowsum_f8f8f32`

<a id="gate-7b02fe2409d109f0"></a> 当 `编译分支 FLASHINFER_MMA_CUH_` 生效时，`DType 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L484)

## mma · `::m16n8k16_abf32`

<a id="gate-a12f69f5dfe28cc7"></a> 当 `条件分支 (std::is_same_v<kDataType, __half>)，前项的 else 分支` 生效时，`kDataType`、`__nv_bfloat16` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 128 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/mma.cuh#L128)

## mma · `::mma`

<a id="gate-be7dc1142c603cf9"></a> 以下任选一项：（`InputElem`、`half` 必须满足“类型相同”）；（`InputElem`、`__nv_bfloat16` 必须满足“类型相同”）；（`InputElem`、`__nv_fp8_e4m3` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 32 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mma.cuh#L32)

## mma · `::mma_sync_m16n16k32_row_col_f8f8f32`

<a id="gate-8620770cc67cef9d"></a> 当 `编译分支 FLASHINFER_MMA_CUH_` 生效时，`T 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L219)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::call`

<a id="gate-12b03161b6f2dbb1"></a> `ALayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L100)

<a id="gate-cbee3cce5a8e001b"></a> `ALayout::rank` 必须等于 `1`。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L100)

<a id="gate-ea0c334cdadddd07"></a> `BLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L101)

<a id="gate-0692ab3efd24b3f7"></a> `BLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L101)

<a id="gate-453d91a350a4ebde"></a> `CLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L102)

<a id="gate-9d6fbb7a81cff8b3"></a> `CLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L102)

<a id="gate-ba33e44586d4220b"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L99)

<a id="gate-468d3a871a1b350d"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@71275920 第 99 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L99)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
