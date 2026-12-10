# PORTABLE · 内核配置如何取值（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9a0804de9d9bc"></a> `hgemm_mma_stage_swizzle`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L826)

<a id="rule-ebe0512687604"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L470)

<a id="rule-bc710ca1860e2"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L652)

<a id="rule-c41977e474286"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L657)

<a id="rule-d7aa6ad63ab57"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L839)

<a id="rule-7e763a6ded45e"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L689)

<a id="rule-fd23fb95fa278"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L910)

<a id="rule-af66be4577111"></a> `hgemm_wmma`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L713)

<a id="rule-4214be2c9e1ce"></a> `hgemm_wmma`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L748)

<a id="rule-33c932cd04e1a"></a> `hgemm_wmma`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L783)

<a id="rule-9b2a1bc9390a0"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1040)

<a id="rule-5c3521bbc0fa0"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1162)

<a id="rule-99e0a23db3e6c"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1300)

<a id="rule-71e72c2ff38c7"></a> `hgemm_wmma_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1420)

<a id="rule-5f5eccc5dfc7a"></a> `sgemm_wmma_tf32_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L605)

<a id="rule-d2050bc46d52b"></a> `sgemm_wmma_tf32_stage`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L689)

<a id="rule-5ab474050c652"></a> `hgemm_mma_swizzle`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L561)

<a id="rule-198f3cbf38963"></a> `hgemm_mma_swizzle`。warp 配置 `WARP_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L591)

<a id="rule-7d3edcbdd089b"></a> `mxfp4_quantize`。warp 配置 `_4T_SF_PER_WARP` 取 `WARP_SIZE // _4T_THREADS_PER_SF`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L92)

<a id="rule-f4421e511a031"></a> `util_ptx`。warp 配置 `is_arch_warp` 取 `LOGICAL_WARP_THREADS == detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_ptx.cuh#L149)

<a id="rule-5e413ab90e2b5"></a> `flash_attn_mma_split_kv`。warp 配置 `kWarpTileHeadDimV` 取 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L839)

<a id="rule-70b9adcc9ba63"></a> `flash_attn_mma_tiling_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L875)

<a id="rule-8935c31e77596"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L883)

<a id="rule-201bc593e22c6"></a> `flash_attn_mma_tiling_qkv`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L813)

<a id="rule-d44c332d27401"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L821)

<a id="rule-7d94a0bbd2d91"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L821)

<a id="rule-c6fec8630cd6d"></a> `flash_attn_mma_tiling_qk_swizzle_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1012)

<a id="rule-4831e10f0b0e8"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1013)

<a id="rule-3c94c28cbbb6e"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L951)

<a id="rule-690f7ff777dec"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L926)

<a id="rule-755da385a1952"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L954)

<a id="rule-e845d6a515510"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L929)

<a id="rule-83112c88fbcae"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L955)

<a id="rule-3724142c877bc"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L962)

<a id="rule-7160690a3613f"></a> `flash_attn_mma_split_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L715)

<a id="rule-2ad31b6e50da7"></a> `flash_attn_mma_share_kv`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L893)

<a id="rule-9159fd5b37193"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L905)

<a id="rule-4c7de64411ae8"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L889)

<a id="rule-33de63fe73f36"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L969)

<a id="rule-01f2e73f3088d"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L983)

<a id="rule-8d91cdde4c37a"></a> `flash_attn_mma_share_qkv`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L796)

<a id="rule-1a7c711cded5f"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L805)

<a id="rule-d4d6fadca5892"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L790)

<a id="rule-803b9684e2128"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L782)

<a id="rule-5834032979c84"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L859)

<a id="rule-6d60daa880904"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L873)

<a id="rule-22b7d0e98bc13"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenK` 取 `(kHeadDim < 128) ? 8 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L885)

<a id="rule-6cdb9802a766b"></a> `flash_attn_mma_share_kv`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L885)

<a id="rule-3a5398bac8457"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L897)

<a id="rule-24e4968e274c1"></a> `flash_attn_mma_share_qkv`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L788)

<a id="rule-493cd313d10fa"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L797)

<a id="rule-d097c24f2328b"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L881)

<a id="rule-1319907d6d06b"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L782)

<a id="rule-58470da411497"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L774)

<a id="rule-4cb99016d808a"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L961)

<a id="rule-f1527030d94c0"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L975)

<a id="rule-592ba3161cb72"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L851)

<a id="rule-9205a255c1fff"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenK` 取 `(kStage > 1) ? 4 : 8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L865)

<a id="rule-828e035972d7f"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。warp 配置 `kWarpTileSeqLenK` 取 `2 * kMmaTileSeqLenQ`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L999)

<a id="rule-deeca6071d3a5"></a> `flash_attn_mma_split_kv`。warp 配置 `kWarpTileSeqLenK` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L838)

<a id="rule-83886918512bb"></a> `flash_attn_mma_share_kv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L886)

<a id="rule-070682ecfd886"></a> `flash_attn_mma_share_kv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L894)

<a id="rule-8634c3e5df4f3"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L898)

<a id="rule-38134a6755649"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L906)

<a id="rule-46a252ea05f87"></a> `flash_attn_mma_share_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L789)

<a id="rule-b6cd147fd0d5a"></a> `flash_attn_mma_share_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L797)

<a id="rule-351e46af1f235"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L798)

<a id="rule-6a6f1f059d1d6"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L806)

<a id="rule-bbc2e7c34c937"></a> `flash_attn_mma_split_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L716)

<a id="rule-8cf4f8a025d50"></a> `flash_attn_mma_tiling_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L876)

<a id="rule-6225e05b63ecb"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L884)

<a id="rule-b3648ed523af5"></a> `flash_attn_mma_tiling_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L814)

<a id="rule-42be90459e771"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L822)

<a id="rule-ea6d9ec22ef27"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L882)

<a id="rule-3e8c7b1289c9c"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L890)

<a id="rule-b2f743888d7a2"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L783)

<a id="rule-2e8c94b3bb976"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L791)

<a id="rule-3e518dae4bbe1"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L775)

<a id="rule-c11474c824f65"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L783)

<a id="rule-8beda67fc19dd"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L822)

<a id="rule-ef3299b0fb72a"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L962)

<a id="rule-a4d6863d84a7d"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L970)

<a id="rule-8eed0bddd844b"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L976)

<a id="rule-c00ad4cfdd4bf"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L984)

<a id="rule-87a3821f5c1e3"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L996)

<a id="rule-d736ad7ada373"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L1005)

<a id="rule-b00e6881f65ec"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L852)

<a id="rule-27b6d39a8c817"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L860)

<a id="rule-2da7e122fea91"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L866)

<a id="rule-532bce1f431f8"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L874)

<a id="rule-9a09d8f7a310f"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L878)

<a id="rule-58c4674e82451"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L886)

<a id="rule-37939c7475746"></a> `flash_attn_mma_tiling_qk_swizzle_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1013)

<a id="rule-9a955fdc67ff1"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1014)

<a id="rule-20900f048141f"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L1000)

<a id="rule-8e98032300c9e"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L952)

<a id="rule-4b8e8d6f7770c"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L927)

<a id="rule-81185271dc893"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L955)

<a id="rule-bcf003f32fe2f"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L930)

<a id="rule-c2509c7bdf9ff"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。warp 配置 `kWarpTileSeqLenP` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L956)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
