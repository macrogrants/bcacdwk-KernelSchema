# PORTABLE · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4235cf95745f0"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 256) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L991)

<a id="rule-b02c02c85d615"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 256) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L873)

<a id="rule-20b5cdd2fb557"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 256) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1000)

<a id="rule-a928ba5a58de6"></a> `flash_attn_mma_split_kv`。tile 配置 `kMmaTileSeqLenP` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L833)

<a id="rule-8edc171d6d51a"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L882)

<a id="rule-b8015985539e0"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L894)

<a id="rule-57bc8f7ecc4dd"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L785)

<a id="rule-50b1a33e73f1c"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L794)

<a id="rule-79d12af5bab5b"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L878)

<a id="rule-a59686eaa817a"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L779)

<a id="rule-a6f083c382b2f"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L771)

<a id="rule-88ceb9a889593"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L958)

<a id="rule-7c29191fc7347"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L972)

<a id="rule-c8ca38debc80b"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L848)

<a id="rule-757dd4a899bbf"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenP` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L862)

<a id="rule-9dfe233a20b0e"></a> `launch_templates`。tile 配置 `kMmaTileSeqLenP` 取 `getConfigMmaTileSeqLenQP<kHeadDim>()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L331)

<a id="rule-aba036b80c8cd"></a> `launch_templates`。tile 配置 `kMmaTileSeqLenQP` 取 `(kHeadDim <= kMaxDForSmallBlockTile) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L69)

<a id="rule-a4d0c7636e14a"></a> `launch_templates`。tile 配置 `kMmaTileSeqLenQP` 取 `(kHeadDim <= kMaxDForSmallBlockTile) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L71)

<a id="rule-522d7f35c22ba"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(2 * kHeadDim) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L992)

<a id="rule-5a2825312cd36"></a> `flash_attn_mma_split_q`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L710)

<a id="rule-adaaa54a2bf53"></a> `flash_attn_mma_tiling_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L870)

<a id="rule-68ac9f2704023"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L878)

<a id="rule-0f2f173663f62"></a> `flash_attn_mma_tiling_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L808)

<a id="rule-93588981376a3"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L816)

<a id="rule-d52da2d708abb"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L816)

<a id="rule-b3c464151ac62"></a> `flash_attn_mma_tiling_qk_swizzle_q`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1007)

<a id="rule-6caf3fb3e60d7"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1008)

<a id="rule-c00ec26b2015f"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L946)

<a id="rule-080cde17fb6cf"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L921)

<a id="rule-fecbd59d661a2"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L949)

<a id="rule-31acd9a12d0ca"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L924)

<a id="rule-9748b14ec3513"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L950)

<a id="rule-560cc7dc82034"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L957)

<a id="rule-710ed65ff0d93"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L888)

<a id="rule-8c6b977d29b83"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L900)

<a id="rule-270549791e014"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L791)

<a id="rule-c44a901faf531"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L800)

<a id="rule-8e0373717e65f"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L884)

<a id="rule-39a4f50e6e74b"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L785)

<a id="rule-e404d5c779564"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L777)

<a id="rule-9227c67be6399"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L964)

<a id="rule-d9f8989229e60"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L978)

<a id="rule-9eb1cab24f996"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L854)

<a id="rule-e6a4129301fa8"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L868)

<a id="rule-ff8e5d9e3723d"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L880)

<a id="rule-ebee3be2f93e6"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 256) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L989)

<a id="rule-8ec6b0d2bf83b"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 256) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L871)

<a id="rule-3d92f61674606"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `(kHeadDim < 256) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L998)

<a id="rule-7d2f22b158ea6"></a> `flash_attn_mma_split_kv`。tile 配置 `kMmaTileSeqLenQ` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L832)

<a id="rule-676bf71e2bcfb"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L880)

<a id="rule-f26092f7a4fbc"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L892)

<a id="rule-83db4c7301d82"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L783)

<a id="rule-0f77f29a2d525"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L792)

<a id="rule-3b4fc4bb96724"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L876)

<a id="rule-8679c5f328c50"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L777)

<a id="rule-dfbabb458edcf"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L769)

<a id="rule-903215c568a08"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L956)

<a id="rule-99f3d7840f44f"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L970)

<a id="rule-7b4129523972f"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L846)

<a id="rule-abb70f4bdd789"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenQ` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L860)

<a id="rule-e9b8adee03957"></a> `launch_templates`。tile 配置 `kMmaTileSeqLenQ` 取 `getConfigMmaTileSeqLenQP<kHeadDim>()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L329)

<a id="rule-02afea9df6351"></a> `launch_templates`。tile 配置 `kValTileHeadDimV` 取 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L92)

<a id="rule-5c7371328b97a"></a> `launch_templates`。tile 配置 `kValTileHeadDimV` 取 `getConfigWarpTileHeadDimV<kHeadDim>()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L336)

<a id="rule-c13f7c0feaf12"></a> `launch_templates`。tile 配置 `kValTileSeqLenK` 取 `getConfigWarpTileSeqLenK<kHeadDim>()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L334)

<a id="rule-6247e8557ed84"></a> `launch_templates`。tile 配置 `kValTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L335)

<a id="rule-97fb0673ffe8d"></a> `launch_templates`。tile 配置 `kValTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L333)

<a id="rule-5439f6f395abd"></a> `catch2_test_device_decoupled_look_back`。tile 配置 `max_tiles` 取 `1024 * 1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L104)

<a id="rule-9d8486f3dcf83"></a> `catch2_test_device_decoupled_look_back`。tile 配置 `num_tiles` 取 `GENERATE_COPY(take(c2h::adjust_seed_count(10), random(1, max_tiles)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L106)

<a id="rule-9538f96955c21"></a> `all_reduce`。tile 配置 `tilePack` 取 `UnrollPacks*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_reduce.cuh#L30)

<a id="rule-e1fc1b69d3eac"></a> `reduce_scatter`。tile 配置 `tilePack` 取 `UnrollPacks*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/reduce_scatter.cuh#L28)

<a id="rule-72719f0ed7a19"></a> `ffpa_attn_fwd`。tile 配置 `tile_V_d` 取 `(j >> 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L584)

<a id="rule-d8b8b8bee81c7"></a> `ffpa_attn_fwd`。tile 配置 `tile_V_d` 取 `(j >> 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1481)

<a id="rule-ed39d0f72df37"></a> `ffpa_attn_fwd`。tile 配置 `tile_V_d` 取 `(j >> 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1569)

<a id="rule-830185ed4ecf1"></a> `ffpa_attn_fwd`。tile 配置 `tile_V_d` 取 `(j >> 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1699)

<a id="rule-90d045c700467"></a> `catch2_test_grid_even_share`。tile 配置 `tile_items` 取 `GENERATE_COPY(values({-1, 0, 1}))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_grid_even_share.cu#L33)

<a id="rule-df71bda393099"></a> `catch2_test_grid_even_share`。tile 配置 `tile_items` 取 `GENERATE_COPY(values({1, 20, 37, 100, 2000, 1 << 20, cuda::std::numeric_limits<int>::max()}))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_grid_even_share.cu#L65)

<a id="rule-885a818d42558"></a> `hgemv`。warp 大小 `K_WARP_SIZE` 取 `(WARP_SIZE + ROW_PER_WARP - 1) / ROW_PER_WARP`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L95)

<a id="rule-1c01fc45883d2"></a> `notes-v1`。warp 大小 `K_WARP_SIZE` 取 `(WARP_SIZE + ROW_PER_WARP - 1) / ROW_PER_WARP`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L266)

<a id="rule-08e27ae45ca24"></a> `sgemv`。warp 大小 `K_WARP_SIZE` 取 `(WARP_SIZE + ROW_PER_WARP - 1) / ROW_PER_WARP`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L93)

<a id="rule-c613639f14cda"></a> `global_memory_coalescing`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L295)

<a id="rule-e0ad745ef616a"></a> `gpu_pipe_microbench`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L67)

<a id="rule-f815429a2a98d"></a> `utils`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L256)

<a id="rule-55ff01650fc04"></a> `catch2_test_warp_reduce`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L31)

<a id="rule-7126994f5c6f4"></a> `global_memory_coalescing`。warp 数 `BLOCK_PERM_WARPS` 取 `BLOCK_PERM_THREADS // WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L324)

<a id="rule-d67896a4bc965"></a> `gdn_decode_nontranspose`。warp 数 `NUM_WARPS_LARGE_NT` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L44)

<a id="rule-5416913460b44"></a> `kda_decode`。warp 数 `NUM_WARPS_LARGE` 取 `8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L60)

<a id="rule-a870eeef50cb5"></a> `dot_product`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L38)

<a id="rule-831fc8f400482"></a> `dot_product`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L66)

<a id="rule-4c5bdc3ef0dae"></a> `dot_product`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L116)

<a id="rule-a52a9d0d70f60"></a> `dot_product`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L141)

<a id="rule-ec55067c973e8"></a> `dot_product`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L171)

<a id="rule-ca719258b39c3"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L173)

<a id="rule-ccb401b4426ed"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L190)

<a id="rule-a278acc76ead9"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L290)

<a id="rule-ac297b74a7af7"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L317)

<a id="rule-51338e8af3a97"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L346)

<a id="rule-b7c1751ebd47f"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L374)

<a id="rule-9b4c0543055fc"></a> `notes-v1`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v1.cu#L453)

<a id="rule-705ed051978ce"></a> `notes-v2`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L213)

<a id="rule-08bc7a6937f80"></a> `notes-v2`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L233)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
