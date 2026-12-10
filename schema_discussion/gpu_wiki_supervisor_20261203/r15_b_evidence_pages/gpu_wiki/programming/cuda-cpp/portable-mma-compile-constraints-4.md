# PORTABLE mma · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## flash_attn_mma_split_kv · `::flash_attn_mma_stages_split_kv_kernel`

<a id="gate-8171b5b3510c8dfa"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 37 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L37)

<a id="gate-d9c7f46093752778"></a> 同时满足：（`kMmaTileSeqLenP` 必须等于 `2`）；（`kMmaTileHeadDimV` 必须等于 `4`）。 [LeetCUDA@a7d8838d 第 40 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L40)

<a id="gate-bb86480d63b920c7"></a> 同时满足：（`kMmaTileSeqLenQ` 必须等于 `2`）；（`kMmaTileSeqLenK` 必须等于 `4`）。 [LeetCUDA@a7d8838d 第 39 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L39)

<a id="gate-780b071491bdd241"></a> 同时满足：（`kPad` 最小为 `0`）；（`kPad` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 47 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L47)

<a id="gate-16c788d570158e70"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 46 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L46)

<a id="gate-2806cfa61dd5601e"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `2`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 43 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L43)

<a id="gate-6f3f0a129d16973d"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `2`）；（`kWarpTileSeqLenK` 必须等于 `2`）。 [LeetCUDA@a7d8838d 第 41 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L41)

<a id="gate-4f24a4f224a0414c"></a> `kWarpTileSeqLenQ` 最小为 `2`。 [LeetCUDA@a7d8838d 第 789 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L789)

## flash_attn_mma_split_q · `::flash_attn_mma_stages_split_q_kernel`

<a id="gate-b7fd45b7a653cce2"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 59 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L59)

<a id="gate-5c9c47dce7a381ea"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 62 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L62)

<a id="gate-0b83890a3bc1034e"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 61 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L61)

<a id="gate-a533c4d7f05d32bb"></a> 同时满足：（`kPad` 最小为 `0`）；（`kPad` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 70 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L70)

<a id="gate-42c48cfbae6bf7d2"></a> 同时满足：（`kStage` 必须大于 `0`）；（`kStage` 必须小于 `3`）。 [LeetCUDA@a7d8838d 第 69 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L69)

<a id="gate-e2f88b72877ebf3c"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 66 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L66)

<a id="gate-a75ada8203e3a7da"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 63 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L63)

## flash_attn_mma_tiling_qk · `::flash_attn_mma_stages_split_q_tiling_qk_kernel`

<a id="gate-7891ca06cad6b376"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 100 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L100)

<a id="gate-852ed24e7d1d50bd"></a> 以下任选一项：（`kIsVCanLoadIn128b` 必须为真）；（`kIsVCanLoadIn64b` 必须为真）。 [LeetCUDA@a7d8838d 第 163 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L163)

<a id="gate-2dbb93eb9d457fe9"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 81 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L81)

<a id="gate-c5978236a56d4973"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L84)

<a id="gate-14483efe5da08ad6"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L83)

<a id="gate-825edfde1adaf6f1"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 91 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L91)

<a id="gate-251221f5b6df3ef0"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 94 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L94)

<a id="gate-e37834d5cb470596"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 93 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L93)

<a id="gate-e94d11ea41b2b653"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L95)

<a id="gate-ea6fd2089bde7205"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 92 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L92)

<a id="gate-23d89145cbff770e"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 684 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L684)

<a id="gate-af1fc043fb6761c7"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 704 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L704)

<a id="gate-b11f93f3d8f5c3c4"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 791 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L791)

<a id="gate-cacdcda6f6137594"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 821 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L821)

<a id="gate-eab6801e0ff479e0"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L88)

<a id="gate-4e90fe61bc64d1f9"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 356 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L356)

<a id="gate-69c938da082bb7bb"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 395 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L395)

<a id="gate-6bf7e734c776988a"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 460 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L460)

<a id="gate-805263d43e063737"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 499 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L499)

<a id="gate-a3166106a35e3474"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 85 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L85)

## flash_attn_mma_tiling_qk_F32F16F16F32 · `::flash_attn_mma_stages_split_q_tiling_qk_acc_f32_kernel`

<a id="gate-f3762964c85c320f"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 101 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L101)

<a id="gate-3c3ab39ee23419ce"></a> 以下任选一项：（`kIsVCanLoadIn128b` 必须为真）；（`kIsVCanLoadIn64b` 必须为真）。 [LeetCUDA@a7d8838d 第 164 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L164)

<a id="gate-1cd37a97482c1df0"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 82 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L82)

<a id="gate-6ae5d0380efef6e4"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 85 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L85)

<a id="gate-907e4c73862b555a"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L84)

<a id="gate-20986c5129803e7a"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 92 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L92)

<a id="gate-afe1595be229d352"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L95)

<a id="gate-5b766159dc75871b"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 94 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L94)

<a id="gate-704a3807b5dcccee"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 96 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L96)

<a id="gate-9208426ccba0022d"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 93 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L93)

<a id="gate-0dde227978add337"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 690 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L690)

<a id="gate-db2f0092e3a323af"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 712 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L712)

<a id="gate-2f330c303287e504"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 799 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L799)

<a id="gate-b67d6b57d9735d96"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 829 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L829)

<a id="gate-72d4f69e527ef809"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L89)

<a id="gate-f76dfe1f643e309f"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 357 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L357)

<a id="gate-0f205f39b49b1adc"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 396 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L396)

<a id="gate-ac9e17cbe8398904"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 463 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L463)

<a id="gate-85f536d297db1334"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 502 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L502)

<a id="gate-b7e01faadb079de4"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L86)

## flash_attn_mma_tiling_qk_F32F16F16F32_rr · `::flash_attn_mma_stages_split_q_tiling_qk_acc_f32_rr_kernel`

<a id="gate-64a269df705d12c7"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 101 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L101)

<a id="gate-4e574247bee58810"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 82 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L82)

<a id="gate-acb3e60eab3f7069"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 85 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L85)

<a id="gate-ec334b54dbb84931"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L84)

<a id="gate-2f6515827cd24f56"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 92 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L92)

<a id="gate-5d6f61dbc4160ca6"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 95 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L95)

<a id="gate-26917ed66ca675d0"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 94 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L94)

<a id="gate-b1248fdcdb4f9506"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 96 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L96)

<a id="gate-71d0f433627fd8f6"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 93 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L93)

<a id="gate-3c40fcb04a05a856"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 498 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L498)

<a id="gate-ddbf8431c7e20327"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 544 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L544)

<a id="gate-d298b4d8370d8932"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 738 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L738)

<a id="gate-e00a557cfdafa770"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 768 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L768)

<a id="gate-4298a088a3f08faa"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L89)

<a id="gate-f443d22b07d4f515"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 338 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L338)

<a id="gate-442625c19302fdaa"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 377 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L377)

<a id="gate-5c9c6c1ce4ac28fa"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 411 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L411)

<a id="gate-4303e76902103d0e"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 450 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L450)

<a id="gate-635b801312a14976"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L86)

## flash_attn_mma_tiling_qk_swizzle_q · `::flash_attn_mma_stages_split_q_tiling_qk_swizzle_q_kernel`

<a id="gate-e54fa07e82545708"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 237 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L237)

<a id="gate-7a437aa6e78fdc0e"></a> 以下任选一项：（`kIsVCanLoadIn128b` 必须为真）；（`kIsVCanLoadIn64b` 必须为真）。 [LeetCUDA@a7d8838d 第 300 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L300)

<a id="gate-f6bfd9d1aeb3eb50"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 218 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L218)

<a id="gate-e9d6f9c7f14d7fef"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 221 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L221)

<a id="gate-29ca75858d302cdc"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 220 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L220)

<a id="gate-975d48a12e8723fb"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 228 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L228)

<a id="gate-dd1abee113d44a40"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 231 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L231)

<a id="gate-57398c40c8dccf38"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 230 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L230)

<a id="gate-69f7841adbf2ab95"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 232 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L232)

<a id="gate-7bb45f14c22ad8e9"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 229 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L229)

<a id="gate-8a79c79eb491a9cd"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 822 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L822)

<a id="gate-4618eb697c2948ab"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 842 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L842)

<a id="gate-f2b773c2468ec541"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 927 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L927)

<a id="gate-6f78f57b6100fb0a"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 957 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L957)

<a id="gate-c47b060cc4725283"></a> 同时满足：（`kWarpTileSeqLenP` 必须等于 `1`）；（`kWarpTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [LeetCUDA@a7d8838d 第 225 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L225)

<a id="gate-62244f4e708e49f3"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 494 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L494)

<a id="gate-3f543c54ec165920"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 533 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L533)

<a id="gate-3a5e37670fa95610"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 598 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L598)

<a id="gate-03d66dd38ee4bb2e"></a> `kWarpTileSeqLenQ` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 637 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L637)

<a id="gate-5deaead7bdac3927"></a> 同时满足：（`kWarpTileSeqLenQ` 必须等于 `1`）；（`kWarpTileSeqLenK` 最大为 `16`）。 [LeetCUDA@a7d8838d 第 222 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L222)

## flash_attn_mma_tiling_qk_swizzle_q · `::swizzle_permuted_j`

<a id="gate-34b9e14fc0135bc9"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 84 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L84)

<a id="gate-499f18985d9b1def"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 89 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L89)

<a id="gate-d94e1d1dc6fa66c2"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 83 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L83)

## flash_attn_mma_tiling_qk_swizzle_qk · `::flash_attn_mma_stages_split_q_tiling_qk_swizzle_qk_kernel`

<a id="gate-147344766101ece4"></a> `Br` 最小为 `Bc`。 [LeetCUDA@a7d8838d 第 237 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L237)

<a id="gate-4f925feed5b981c3"></a> 以下任选一项：（`kIsVCanLoadIn128b` 必须为真）；（`kIsVCanLoadIn64b` 必须为真）。 [LeetCUDA@a7d8838d 第 300 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L300)

<a id="gate-d1df948a0ea38e25"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 218 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L218)

<a id="gate-841e4a810e8436f6"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 221 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L221)

<a id="gate-b047dd6e0350c4be"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 220 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L220)

<a id="gate-4d504cdad08a399c"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [LeetCUDA@a7d8838d 第 228 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L228)

<a id="gate-8b72c5233be2ecd9"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 231 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L231)

<a id="gate-e077db55b0b1f744"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 230 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L230)

<a id="gate-6d4256e865952a25"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 232 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L232)

<a id="gate-fd6bbf14a2be37ee"></a> 同时满足：（`kStage` 必须小于 `3`）；（`kStage` 必须大于 `0`）。 [LeetCUDA@a7d8838d 第 229 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L229)

<a id="gate-b752492d8a161da9"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 823 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L823)

<a id="gate-68f662d3af065996"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 843 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L843)

<a id="gate-ce8eded50222f59e"></a> `kWarpTileSeqLenP` 必须等于 `1`。 [LeetCUDA@a7d8838d 第 928 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L928)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
