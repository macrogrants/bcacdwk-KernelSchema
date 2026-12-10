# PORTABLE · 内核配置如何取值（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-162420272af7a"></a> `flash_attn_mma_share_qkv_swizzle_qk`。尺寸 `K_tile_size` 取 `(kHeadDim / kMmaAtomK) * Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L901)

<a id="rule-2a8a293667428"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。尺寸 `K_tile_size` 取 `(kHeadDim / kMmaAtomK) * Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L913)

<a id="rule-3d9d655510ee5"></a> `flash_attn_mma_share_kv`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L159)

<a id="rule-eddace95fe365"></a> `flash_attn_mma_share_kv_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L160)

<a id="rule-04e47a93132a3"></a> `flash_attn_mma_share_qkv`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L159)

<a id="rule-77f91699a99d4"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L160)

<a id="rule-62b93fd75a0a8"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L160)

<a id="rule-4901f82fe3b06"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L161)

<a id="rule-52afd0cb5052f"></a> `flash_attn_mma_share_qkv_Os2g`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L155)

<a id="rule-e9f243e22c187"></a> `flash_attn_mma_share_kv_swizzle_q`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L220)

<a id="rule-46ee4e3a342bf"></a> `flash_attn_mma_share_qkv_swizzle_q`。尺寸 `K_tile_size` 取 `Bc * (kHeadDim + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L218)

<a id="rule-57b69939a26f1"></a> `ffpa_attn_fwd`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L153)

<a id="rule-f839d1eb26e51"></a> `ffpa_attn_fwd`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1362)

<a id="rule-cb73cc028baa5"></a> `flash_attn_mma_tiling_qk`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L173)

<a id="rule-8993c8c23b8ae"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L174)

<a id="rule-c6372e8339e33"></a> `flash_attn_mma_tiling_qkv`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L164)

<a id="rule-442d001015e44"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L165)

<a id="rule-0bd125981bd31"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L166)

<a id="rule-2251208f655eb"></a> `flash_attn_mma_tiling_qk_swizzle_q`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L310)

<a id="rule-31d8bb3d7e359"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L310)

<a id="rule-e2a10cdc91d0d"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L312)

<a id="rule-a3c27cbe04e52"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L301)

<a id="rule-2e55a4e4a5f02"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L269)

<a id="rule-d5fe08d48a289"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L301)

<a id="rule-2dada1ffa8e4a"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L269)

<a id="rule-155c2de27c999"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L299)

<a id="rule-3908bfe53b485"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。尺寸 `K_tile_size` 取 `Bc * (kMmaAtomK + kPadK)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L299)

<a id="rule-1422a4114f82e"></a> `flash_attn_mma_share_kv`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L917)

<a id="rule-e55811a4f1f47"></a> `flash_attn_mma_share_kv_F32F16F16F32`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L929)

<a id="rule-7785b84eae4e4"></a> `flash_attn_mma_share_qkv`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L823)

<a id="rule-339483294f3fd"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L832)

<a id="rule-a2ec37615fdff"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L913)

<a id="rule-f7effaa151671"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L817)

<a id="rule-1a0ac79b4f429"></a> `flash_attn_mma_share_qkv_Os2g`。尺寸 `Q_tile_size` 取 `(Br * (kHeadDim + kPadQ))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L804)

<a id="rule-ef324690fcab8"></a> `flash_attn_mma_share_kv_swizzle_q`。尺寸 `Q_tile_size` 取 `(kHeadDim / kMmaAtomK) * Br * (kMmaAtomK + kPadQ)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L994)

<a id="rule-8deaf5e152b21"></a> `flash_attn_mma_share_kv_swizzle_qk`。尺寸 `Q_tile_size` 取 `(kHeadDim / kMmaAtomK) * Br * (kMmaAtomK + kPadQ)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L1008)

<a id="rule-f319098868e06"></a> `flash_attn_mma_share_kv_swizzle_qkv`。尺寸 `Q_tile_size` 取 `(kHeadDim / kMmaAtomK) * Br * (kMmaAtomK + kPadQ)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1028)

<a id="rule-c34f55688dce1"></a> `flash_attn_mma_share_qkv_swizzle_q`。尺寸 `Q_tile_size` 取 `(kHeadDim / kMmaAtomK) * Br * (kMmaAtomK + kPadQ)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L886)

<a id="rule-331475a4bb58a"></a> `flash_attn_mma_share_qkv_swizzle_qk`。尺寸 `Q_tile_size` 取 `(kHeadDim / kMmaAtomK) * Br * (kMmaAtomK + kPadQ)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L900)

<a id="rule-d767816200e22"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。尺寸 `Q_tile_size` 取 `(kHeadDim / kMmaAtomK) * Br * (kMmaAtomK + kPadQ)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L912)

<a id="rule-ad9d3483f0b89"></a> `utils`。尺寸 `SINGLE_KERNEL_TMP_SIZE` 取 `32 * 1024 * 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L207)

<a id="rule-73a3cce14e8b8"></a> `flash_attn_mma_split_kv`。尺寸 `S_tile_size` 取 `Br * (Bc + kPad)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L119)

<a id="rule-d8dba9398c1e2"></a> `example_block_radix_sort`。尺寸 `TILE_SIZE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L60)

<a id="rule-aee0c2fdf3a02"></a> `example_block_radix_sort`。尺寸 `TILE_SIZE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L140)

<a id="rule-abc2e788d71c8"></a> `example_block_reduce`。尺寸 `TILE_SIZE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce.cu#L109)

<a id="rule-2c29a40314f46"></a> `example_block_scan`。尺寸 `TILE_SIZE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L136)

<a id="rule-df1bf64f0bc3a"></a> `flash_attn_mma_share_kv`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L919)

<a id="rule-f6cfad425c50d"></a> `flash_attn_mma_share_kv_F32F16F16F32`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L931)

<a id="rule-66cffc8665e27"></a> `flash_attn_mma_share_qkv`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L825)

<a id="rule-0bec1b7bcf9c0"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L834)

<a id="rule-2fd291cef6487"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L915)

<a id="rule-740b646be7a81"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L819)

<a id="rule-66fa570d315e5"></a> `flash_attn_mma_share_qkv_Os2g`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L806)

<a id="rule-4af1364a39251"></a> `flash_attn_mma_share_kv_swizzle_q`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L996)

<a id="rule-62733a071aa91"></a> `flash_attn_mma_share_kv_swizzle_qk`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L1010)

<a id="rule-e44ed5977acb3"></a> `flash_attn_mma_share_qkv_swizzle_q`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L888)

<a id="rule-5c21928bb312b"></a> `flash_attn_mma_share_qkv_swizzle_qk`。尺寸 `V_tile_size` 取 `(Bc * (kHeadDim + kPadV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L902)

<a id="rule-6ff26645301fa"></a> `flash_attn_mma_share_kv_swizzle_qkv`。尺寸 `V_tile_size` 取 `(Bc / kMmaAtomK) * kHeadDim * (kMmaAtomK + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1030)

<a id="rule-d36a10f7a4125"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。尺寸 `V_tile_size` 取 `(Bc / kMmaAtomK) * kHeadDim * (kMmaAtomK + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L914)

<a id="rule-3e9ea3bcb19c0"></a> `flash_attn_mma_share_kv`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L160)

<a id="rule-5cf13a9748513"></a> `flash_attn_mma_share_kv_F32F16F16F32`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L161)

<a id="rule-fd31d5e263181"></a> `flash_attn_mma_share_qkv`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L160)

<a id="rule-12672f7da993e"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L161)

<a id="rule-612faf51a8ce2"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L161)

<a id="rule-6e6bd963e99c9"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L162)

<a id="rule-4c62e9ccedae1"></a> `flash_attn_mma_share_qkv_Os2g`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L156)

<a id="rule-d631e8886ac61"></a> `flash_attn_mma_share_kv_swizzle_q`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L221)

<a id="rule-d2365b6084760"></a> `flash_attn_mma_share_kv_swizzle_qk`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L222)

<a id="rule-3e1d1a53e4f18"></a> `flash_attn_mma_share_qkv_swizzle_q`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L219)

<a id="rule-169ade62e1ea9"></a> `flash_attn_mma_share_qkv_swizzle_qk`。尺寸 `V_tile_size` 取 `Bc * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L220)

<a id="rule-1c65180d9882f"></a> `ffpa_attn_fwd`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L154)

<a id="rule-35975a7c55414"></a> `ffpa_attn_fwd`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1363)

<a id="rule-f56a5db2ba1ac"></a> `flash_attn_mma_tiling_qkv`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L165)

<a id="rule-c512a347a411f"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L166)

<a id="rule-9e9af8a066f4d"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L167)

<a id="rule-51e933f80dd66"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L302)

<a id="rule-9e3861d212f1b"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L270)

<a id="rule-091737f0c5471"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L302)

<a id="rule-abb6222ed6653"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L270)

<a id="rule-523a7b0b57354"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L300)

<a id="rule-748267042e536"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。尺寸 `V_tile_size` 取 `Bc * (kMmaAtomN * 2 + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L300)

<a id="rule-8ca01b0a03077"></a> `flash_attn_mma_tiling_qk`。尺寸 `V_tile_size` 取 `kMmaAtomK * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L174)

<a id="rule-1c569bc2632e0"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。尺寸 `V_tile_size` 取 `kMmaAtomK * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L175)

<a id="rule-af7d984be41f6"></a> `flash_attn_mma_tiling_qk_swizzle_q`。尺寸 `V_tile_size` 取 `kMmaAtomK * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L311)

<a id="rule-b77862d231ab5"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。尺寸 `V_tile_size` 取 `kMmaAtomK * (kHeadDim + kPadV)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L311)

<a id="rule-f4811406c308b"></a> `plugin`。尺寸 `defaultCeSyncPoolSize` 取 `8`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/plugin.cc#L32)

<a id="rule-5b8f4bdda638f"></a> `plugin`。尺寸 `defaultKernelLaunchPoolSize` 取 `8`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/plugin.cc#L29)

<a id="rule-8f4a5fc31e3bf"></a> `gemm`。尺寸 `tensor_a_size` 取 `args.batch * problem_size.m() * problem_size.k()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L235)

<a id="rule-c03eec36fd0a8"></a> `gemm`。尺寸 `tensor_a_size` 取 `args.batch * problem_size.m() * problem_size.k()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L235)

<a id="rule-55391a2fe7497"></a> `gemm`。尺寸 `tensor_a_size` 取 `args.batch * problem_size.m() * problem_size.k()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L235)

<a id="rule-12fea980fead4"></a> `gemm`。尺寸 `tensor_b_size` 取 `args.batch * problem_size.k() * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/gemm.py#L250)

<a id="rule-a13bf9653c1ee"></a> `gemm`。尺寸 `tensor_b_size` 取 `args.batch * problem_size.k() * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/gemm.py#L250)

<a id="rule-057d90c3d57f4"></a> `gemm`。尺寸 `tensor_b_size` 取 `args.batch * problem_size.k() * problem_size.n()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/gemm.py#L250)

<a id="rule-98417eac6d040"></a> `all_gather`。尺寸 `tileSize` 取 `UnrollPacks*WARP_SIZE*BytePerPack`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_gather.cuh#L24)

<a id="rule-b381e7951fdc3"></a> `reduce_scatter`。尺寸 `tileSize` 取 `tilePack * BytePerPack`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/reduce_scatter.cuh#L29)

<a id="rule-5d5bf82b3f21d"></a> `all_reduce`。尺寸 `tileSize` 取 `tilePack*BytePerPack`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/all_reduce.cuh#L31)

<a id="rule-9fac852d6ae7d"></a> `catch2_test_warp_load`。尺寸 `tile_size` 取 `ITEMS_PER_THREAD * LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L25)

<a id="rule-541e881590127"></a> `catch2_test_warp_store`。尺寸 `tile_size` 取 `ITEMS_PER_THREAD * LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L23)

<a id="rule-31d4df613211c"></a> `catch2_test_block_load_to_shared`。尺寸 `tile_size` 取 `ItemsPerThread * ThreadsInBlock`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L33)

<a id="rule-59b1eba4ab78f"></a> `catch2_test_block_load_to_shared`。尺寸 `tile_size` 取 `ItemsPerThread * ThreadsInBlock`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L104)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
