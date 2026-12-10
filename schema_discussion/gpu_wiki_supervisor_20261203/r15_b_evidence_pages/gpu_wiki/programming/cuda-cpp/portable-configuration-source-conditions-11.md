# PORTABLE · 内核配置如何取值（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9c044c5c39542"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L963)

<a id="rule-7f09edf99fb36"></a> `flash_attn_mma_split_kv`。warp 配置 `kWarpTileSeqLenP` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L837)

<a id="rule-3e3c09b34f29d"></a> `flash_attn_mma_share_kv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L884)

<a id="rule-590addb88d727"></a> `flash_attn_mma_share_kv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L892)

<a id="rule-1d7bc7bb9bf29"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L896)

<a id="rule-4e57102d45747"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L904)

<a id="rule-a6f98f3c2b83a"></a> `flash_attn_mma_share_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L787)

<a id="rule-215c3ab7495e7"></a> `flash_attn_mma_share_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L795)

<a id="rule-e926996daa909"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L796)

<a id="rule-a17afe84b04da"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L804)

<a id="rule-1c4fca1591490"></a> `flash_attn_mma_split_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L714)

<a id="rule-4a663b5cdb2d8"></a> `flash_attn_mma_tiling_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L874)

<a id="rule-9d9ab959316c2"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L882)

<a id="rule-23df40877b4bb"></a> `flash_attn_mma_tiling_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L812)

<a id="rule-5e11b77ad285d"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L820)

<a id="rule-f6c7a53d8360c"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L880)

<a id="rule-28bec5fee8d3a"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L888)

<a id="rule-5f45a94cbea05"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L781)

<a id="rule-eb1ba097e8a31"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L789)

<a id="rule-b54fed10c5dca"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L773)

<a id="rule-0f099691c88da"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L781)

<a id="rule-fa1dd82a4a618"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L820)

<a id="rule-9d8a8dc6604b5"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L960)

<a id="rule-ca091032fbf06"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L968)

<a id="rule-b1e26653651b1"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L974)

<a id="rule-4fb8dabc37d53"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L982)

<a id="rule-9beda185f1e28"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L993)

<a id="rule-ce81870ffd87b"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1002)

<a id="rule-e00f6004c78f1"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L850)

<a id="rule-5ef443cf9cdcc"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L858)

<a id="rule-655f61f8066ab"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L864)

<a id="rule-49333d6d7b80a"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L872)

<a id="rule-fca470d77e445"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L875)

<a id="rule-e5dfa9a62901f"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L884)

<a id="rule-db62f92f4ebfd"></a> `flash_attn_mma_tiling_qk_swizzle_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1011)

<a id="rule-ae12e43f8bff3"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1012)

<a id="rule-a8fc0f040b878"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L996)

<a id="rule-0b457e7a25ace"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L950)

<a id="rule-cc7927e48c6e2"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L925)

<a id="rule-edfa3ee3c5358"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L953)

<a id="rule-0bbce03354c59"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L928)

<a id="rule-6a7797439c446"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L954)

<a id="rule-f7549503e7005"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenQ` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L961)

<a id="rule-849c95111363c"></a> `flash_attn_mma_split_kv`。warp 配置 `kWarpTileSeqLenQ` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L836)

<a id="rule-c42d413298af2"></a> `mha_components`。warp 配置 `quadPerWarp` 取 `warp_size / 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_components.cuh#L42)

<a id="rule-cd3065116fabb"></a> `all_gather`。warp 配置 `smemSizePerWarp` 取 `ncclTmaShmemScratchWarpSize()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_gather.cuh#L33)

<a id="rule-3a70382b7f035"></a> `all_reduce`。warp 配置 `smemSizePerWarp` 取 `ncclTmaShmemScratchWarpSize()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_reduce.cuh#L41)

<a id="rule-0e54f2fc3d8d1"></a> `reduce_scatter`。warp 配置 `smemSizePerWarp` 取 `ncclTmaShmemScratchWarpSize()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/reduce_scatter.cuh#L38)

<a id="rule-2e4df6f9415e3"></a> `ffpa_attn_fwd`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L131)

<a id="rule-4351a2e06ee18"></a> `ffpa_attn_fwd`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1340)

<a id="rule-cfe36e3b0f25d"></a> `flash_attn_mma_share_kv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L110)

<a id="rule-aa8c34420a14d"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L111)

<a id="rule-7149ae08468c0"></a> `flash_attn_mma_share_qkv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L110)

<a id="rule-228ff3e53a334"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L111)

<a id="rule-a238885f26bfc"></a> `flash_attn_mma_split_q`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L90)

<a id="rule-ac44191975945"></a> `flash_attn_mma_tiling_qk`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L116)

<a id="rule-78b7c6436d786"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L117)

<a id="rule-2a8ad67a3d83c"></a> `flash_attn_mma_tiling_qkv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L115)

<a id="rule-970adfa4f563f"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L116)

<a id="rule-fecbe0f9d947f"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L111)

<a id="rule-ba27e3a996828"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L112)

<a id="rule-302409d3fe211"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L106)

<a id="rule-a8c1f2f0e18b9"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L117)

<a id="rule-da674f6a3d3d7"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L169)

<a id="rule-d98e26d6c1fb4"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L169)

<a id="rule-7b13d4f6153dd"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L169)

<a id="rule-665694c762b9f"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L169)

<a id="rule-d76b2678fb4dc"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L169)

<a id="rule-0321b21dea7aa"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L167)

<a id="rule-6193a75138b2b"></a> `flash_attn_mma_tiling_qk_swizzle_q`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L253)

<a id="rule-aae02581bf8c4"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L253)

<a id="rule-9f991259970f0"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L253)

<a id="rule-983235047eff4"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L252)

<a id="rule-182c14448e1c3"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L220)

<a id="rule-21cbb6682442a"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L252)

<a id="rule-a472a00120e56"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L220)

<a id="rule-9181d1a1497fa"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L250)

<a id="rule-ea07c1309ca69"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L250)

<a id="rule-148724abc18c5"></a> `flash_attn_mma_split_kv`。warp 配置 `warp_KV` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L66)

<a id="rule-89acf70c4be38"></a> `ffpa_attn_fwd`。warp 配置 `warp_QP` 取 `threadIdx.x / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L130)

<a id="rule-1e85eaa55a0de"></a> `ffpa_attn_fwd`。warp 配置 `warp_QP` 取 `threadIdx.x / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1339)

<a id="rule-697385ac1c833"></a> `flash_attn_mma_split_kv`。warp 配置 `warp_QP` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L65)

<a id="rule-b701d132f2cbf"></a> `flash_attn_mma_share_kv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L109)

<a id="rule-414a161cdcffe"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L110)

<a id="rule-ebc0e6edb9f20"></a> `flash_attn_mma_share_qkv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L109)

<a id="rule-76d0ca843302b"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L110)

<a id="rule-7ad8fd13d5bcf"></a> `flash_attn_mma_split_q`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L89)

<a id="rule-6c44ee4e3ea61"></a> `flash_attn_mma_tiling_qk`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L115)

<a id="rule-b56e9861bd243"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L116)

<a id="rule-48fa6a35bffe9"></a> `flash_attn_mma_tiling_qkv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L114)

<a id="rule-d1a9ce7fa2ccf"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L115)

<a id="rule-73a77a7fd3ed5"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L110)

<a id="rule-85c2c96ece81f"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L111)

<a id="rule-7a90b73b52bb6"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L105)

<a id="rule-35987d76b3b0f"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L116)

<a id="rule-cab9ee7b7b0dd"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L168)

<a id="rule-48bb2af73c978"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L168)

<a id="rule-3c8fb48145267"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L168)

<a id="rule-041f9bdb37977"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L168)

<a id="rule-6c2c620b463eb"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L168)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
