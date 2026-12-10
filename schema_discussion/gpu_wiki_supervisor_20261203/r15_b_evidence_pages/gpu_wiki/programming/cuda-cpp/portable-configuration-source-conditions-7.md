# PORTABLE · 内核配置如何取值（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1181345cfcd9b"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L819)

<a id="rule-bf2cf121003d3"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L879)

<a id="rule-5f11f1b568e69"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L887)

<a id="rule-82102c79f2bee"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L780)

<a id="rule-518d1f0b8740e"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L788)

<a id="rule-cd86426b8d63b"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L772)

<a id="rule-ebf2a8447b16b"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L780)

<a id="rule-f3870b6206942"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L819)

<a id="rule-31548f795cdb8"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L959)

<a id="rule-efbf1c3ab25fb"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L967)

<a id="rule-5d8dce45e4b9a"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L973)

<a id="rule-985690ec22a71"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L981)

<a id="rule-5ee901c78e998"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L992)

<a id="rule-b2f4e2dd05a76"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1001)

<a id="rule-cd62c4cfa3255"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L849)

<a id="rule-78e451a9c1101"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L857)

<a id="rule-42de5e767a8cc"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L863)

<a id="rule-603f62687fb3b"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L871)

<a id="rule-dc11fe15f5d8a"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L874)

<a id="rule-c72890bd3523f"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L883)

<a id="rule-d001127e66563"></a> `flash_attn_mma_tiling_qk_swizzle_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1010)

<a id="rule-520ecb71f3481"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1011)

<a id="rule-18916d55910b4"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L995)

<a id="rule-cc86bee3c1d71"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L949)

<a id="rule-08534c5613ff0"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L924)

<a id="rule-bab8f185e88da"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L952)

<a id="rule-4fc7694fde931"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L927)

<a id="rule-819b8786bd373"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L953)

<a id="rule-c749fce23e4c8"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L960)

<a id="rule-ef6466a2026a5"></a> `flash_attn_mma_split_kv`。tile 配置 `kMmaTileHeadDimV` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L835)

<a id="rule-64a0022b523bb"></a> `launch_templates`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L330)

<a id="rule-51e26943723a9"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L881)

<a id="rule-444442a18429c"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L889)

<a id="rule-f03eda97421d7"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L893)

<a id="rule-6f2e0e21ccf02"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L901)

<a id="rule-dec6d8dc6414c"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L784)

<a id="rule-82b278f6ae3ea"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L792)

<a id="rule-b6669db751f83"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L793)

<a id="rule-0e9adde2b8ea9"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L801)

<a id="rule-e32af9d692141"></a> `flash_attn_mma_split_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L711)

<a id="rule-9264640491b40"></a> `flash_attn_mma_tiling_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L871)

<a id="rule-d31af561e22ec"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L879)

<a id="rule-ac3894bb7d0be"></a> `flash_attn_mma_tiling_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L809)

<a id="rule-fa2e94869b84f"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L817)

<a id="rule-9ed5a6bb5cf60"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L877)

<a id="rule-8841b00b3aa44"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L885)

<a id="rule-233725e37bfc1"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L778)

<a id="rule-545519126dd24"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L786)

<a id="rule-873c54385fb2a"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L770)

<a id="rule-35202ff7d93ce"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L778)

<a id="rule-d107e831bc2b8"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L817)

<a id="rule-d5b39055c2173"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L957)

<a id="rule-0e63786b8a5a6"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L965)

<a id="rule-407c8296f9042"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L971)

<a id="rule-fc2a43a4e3388"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L979)

<a id="rule-913b7e4d924bf"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L990)

<a id="rule-7e78ae2cfea1c"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L999)

<a id="rule-852589a7072e3"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L847)

<a id="rule-45d096693f2da"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L855)

<a id="rule-a433d713702d7"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L861)

<a id="rule-1f9ed445cab87"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L869)

<a id="rule-4198945bc0840"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L872)

<a id="rule-0adf447a7ba3f"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L881)

<a id="rule-9544a91e44ac6"></a> `flash_attn_mma_tiling_qk_swizzle_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1008)

<a id="rule-d56bc0af906b0"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1009)

<a id="rule-a07f0fc733a48"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L993)

<a id="rule-af52ff8af229c"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L947)

<a id="rule-4fd7f92acd0cf"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L922)

<a id="rule-986210a3f7f14"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L950)

<a id="rule-3050d4891b1eb"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L925)

<a id="rule-ccb185bde7ada"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L951)

<a id="rule-5a3a6f003f4e2"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L958)

<a id="rule-1d086ba14f70c"></a> `flash_attn_mma_split_kv`。tile 配置 `kMmaTileSeqLenK` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L834)

<a id="rule-e04558a43d057"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(2 * kHeadDim) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L994)

<a id="rule-ba4e1c2933892"></a> `flash_attn_mma_split_q`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L712)

<a id="rule-31314bfbccf9b"></a> `flash_attn_mma_tiling_qk`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L872)

<a id="rule-98de3514c9bba"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L880)

<a id="rule-73d175caac8aa"></a> `flash_attn_mma_tiling_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L810)

<a id="rule-5390fe2dc4933"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L818)

<a id="rule-f2d261e2a8b8e"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L818)

<a id="rule-03356d1f40fd3"></a> `flash_attn_mma_tiling_qk_swizzle_q`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1009)

<a id="rule-a520864bd7d04"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1010)

<a id="rule-fbbbf566a6208"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L948)

<a id="rule-d24766f0d5719"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L923)

<a id="rule-101bd23354936"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L951)

<a id="rule-418ebf6c2976a"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L926)

<a id="rule-23628d997e4f9"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L952)

<a id="rule-875c6f7cf5956"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L959)

<a id="rule-4e1e970fb8de8"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L890)

<a id="rule-6625c2eec970c"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L902)

<a id="rule-e2764700dc11d"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L793)

<a id="rule-95fc59b45a06e"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L802)

<a id="rule-dfd47d9a71bae"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L886)

<a id="rule-8eea8cf5c237c"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L787)

<a id="rule-e0dbbc397a261"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L779)

<a id="rule-4c9555e5cad14"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L966)

<a id="rule-70f43c9d92150"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L980)

<a id="rule-2cc24ec5f0536"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L856)

<a id="rule-edd4de8c0372e"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L870)

<a id="rule-876b7d4399383"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `kMmaTileSeqLenP` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L882)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
