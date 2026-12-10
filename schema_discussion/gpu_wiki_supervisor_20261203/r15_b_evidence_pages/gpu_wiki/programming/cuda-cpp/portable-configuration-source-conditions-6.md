# PORTABLE · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b3373913b71eb"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L247)

<a id="rule-2754ff0065722"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L215)

<a id="rule-6a64a170d6647"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L247)

<a id="rule-d9f6d80889951"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L215)

<a id="rule-ec16982adec35"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L245)

<a id="rule-3f36b8826319a"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。tile 配置 `O_tile_id` 取 `Q_tile_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L245)

<a id="rule-f293bd11390f4"></a> `ffpa_attn_fwd`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L128)

<a id="rule-1e091a9e155e5"></a> `ffpa_attn_fwd`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L1337)

<a id="rule-14efd2d1197a9"></a> `flash_attn_mma_share_kv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L104)

<a id="rule-9b02d6c5953c7"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L105)

<a id="rule-228b2295c5dd4"></a> `flash_attn_mma_share_qkv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L104)

<a id="rule-8d199f4aafe1f"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L105)

<a id="rule-40fb182e49d55"></a> `flash_attn_mma_split_kv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L60)

<a id="rule-de66c639f29a9"></a> `flash_attn_mma_split_q`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L84)

<a id="rule-368aca5dff74e"></a> `flash_attn_mma_tiling_qk`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L110)

<a id="rule-900e60b44e550"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L111)

<a id="rule-a655ba58a492d"></a> `flash_attn_mma_tiling_qkv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L109)

<a id="rule-7012eceb09098"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L110)

<a id="rule-263ff104bf695"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L105)

<a id="rule-554390f048c58"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L106)

<a id="rule-b9c95d0823cae"></a> `flash_attn_mma_share_qkv_Os2g`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L100)

<a id="rule-5345cf06db514"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L111)

<a id="rule-0f1688665b1d4"></a> `flash_attn_mma_share_kv_swizzle_q`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L163)

<a id="rule-9c16df8fb3282"></a> `flash_attn_mma_share_kv_swizzle_qk`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L163)

<a id="rule-cb9838599d3cb"></a> `flash_attn_mma_share_kv_swizzle_qkv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L163)

<a id="rule-96f4742413ffa"></a> `flash_attn_mma_share_qkv_swizzle_q`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L163)

<a id="rule-5bf4d64290ca1"></a> `flash_attn_mma_share_qkv_swizzle_qk`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L163)

<a id="rule-38be113a54141"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L161)

<a id="rule-943d4f3aa7159"></a> `flash_attn_mma_tiling_qk_swizzle_q`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L247)

<a id="rule-705731e1a8379"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L247)

<a id="rule-98e3c9c4bb99e"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L247)

<a id="rule-ff54e501d0a7f"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L246)

<a id="rule-fdc3fb311aaee"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L214)

<a id="rule-bf5d8fdeb1b0c"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L246)

<a id="rule-4ef7bfac013ba"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L214)

<a id="rule-0972340f21c63"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L244)

<a id="rule-e1e8b2e17cc69"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L244)

<a id="rule-f03aee3ceb436"></a> `gdn_decode_mtp`。tile 配置 `TILE_K_MTP` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L60)

<a id="rule-8866644be5543"></a> `gdn_decode_nontranspose`。tile 配置 `TILE_K_NT` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L35)

<a id="rule-bcb05d15bf09e"></a> `kda_decode`。tile 配置 `TILE_K` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L44)

<a id="rule-c32f66b65502b"></a> `la_decode`。tile 配置 `TILE_K` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L60)

<a id="rule-ebf0c656ad27d"></a> `gdn_decode_pretranspose`。tile 配置 `TILE_K` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L37)

<a id="rule-3bee48d49ad5a"></a> `la_decode`。tile 配置 `TILE_V_BIG` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L59)

<a id="rule-e2aa7e063dd67"></a> `gdn_decode`。tile 配置 `TILE_V_NT` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L89)

<a id="rule-3f04ffb6907fd"></a> `gdn_decode_nontranspose`。tile 配置 `TILE_V_NT` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L36)

<a id="rule-ba02dd809ae15"></a> `gdn_decode_nontranspose`。tile 配置 `TILE_V_PADDED_NT` 取 `36`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L37)

<a id="rule-84aa2f5910a2d"></a> `kda_decode`。tile 配置 `TILE_V_PADDED` 取 `36`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L46)

<a id="rule-293bf6126ea88"></a> `gdn_decode_nontranspose`。tile 配置 `TILE_V_SMALL_NT` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L38)

<a id="rule-705b7a771957c"></a> `gdn_decode_nontranspose`。tile 配置 `TILE_V_SMALL_PADDED_NT` 取 `20`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L39)

<a id="rule-01ad725af8126"></a> `kda_decode`。tile 配置 `TILE_V_SMALL_PADDED` 取 `20`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L48)

<a id="rule-5f4ef0f54eba0"></a> `kda_decode`。tile 配置 `TILE_V_SMALL` 取 `16`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L47)

<a id="rule-b334e8a76b2c7"></a> `la_decode`。tile 配置 `TILE_V_SMALL` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L58)

<a id="rule-54c44f94c6470"></a> `kda_decode`。tile 配置 `TILE_V` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L45)

<a id="rule-94cff3d66890a"></a> `gdn_decode`。tile 配置 `TILE_V` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L109)

<a id="rule-b155a24676550"></a> `gdn_decode_pretranspose`。tile 配置 `TILE_V` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L36)

<a id="rule-55a997ad7969e"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_M` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L780)

<a id="rule-17bec0f2cb205"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L680)

<a id="rule-8ede8b149ca3b"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L710)

<a id="rule-cace846da6507"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L745)

<a id="rule-49b17f5ae34d3"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1037)

<a id="rule-cf321b3734452"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1159)

<a id="rule-c0977f900eb5c"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1297)

<a id="rule-bdc69a5cdda15"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1417)

<a id="rule-ab88414ebe419"></a> `sgemm_wmma_tf32_stage`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L602)

<a id="rule-47f01bbe18484"></a> `sgemm_wmma_tf32_stage`。tile 配置 `WMMA_TILE_M` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L686)

<a id="rule-d0caf830f263a"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L681)

<a id="rule-3491962c109dc"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L711)

<a id="rule-9435451c35dd5"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L746)

<a id="rule-dc6964e0ab92d"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1038)

<a id="rule-0374502aef9bf"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1160)

<a id="rule-34f9b7c49d497"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1418)

<a id="rule-275e5201850b5"></a> `sgemm_wmma_tf32_stage`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L603)

<a id="rule-1c1b14bc0d1ef"></a> `sgemm_wmma_tf32_stage`。tile 配置 `WMMA_TILE_N` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L687)

<a id="rule-7b3d0c229eb0f"></a> `hgemm_wmma`。tile 配置 `WMMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L781)

<a id="rule-5fe78c9954a3a"></a> `hgemm_wmma_stage`。tile 配置 `WMMA_TILE_N` 取 `4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L1298)

<a id="rule-4a83b223516de"></a> `gemm_base`。tile 配置 `_SM100_DEFAULT_MMA_TILER_MN` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4404)

<a id="rule-3056121e8495e"></a> `gemm_base`。tile 配置 `_SM100_MMA_TILER_MN_CANDIDATES` 取 `[(128, 8), (128, 16), (128, 32), (128, 64), (256, 64), (128, 128), (256, 128), (128, 192), (256, 192), (128, 256), (256, 256)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4378)

<a id="rule-4a43969e06b71"></a> `utils`。tile 配置 `_SM100_MMA_TILER_MN_CANDIDATES` 取 `[(128, 8), (128, 16), (128, 32), (128, 64), (256, 64), (128, 128), (256, 128), (128, 192), (256, 192), (128, 256), (256, 256)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L19)

<a id="rule-2e4e907d7d33d"></a> `nvfp4_quantize`。tile 配置 `_TMA_COL_TILE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L804)

<a id="rule-30141eef9f22c"></a> `nvfp4_quantize`。tile 配置 `_TMA_ROW_TILE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L803)

<a id="rule-a8ab8d0c624e3"></a> `__init__`。tile 配置 `_cuda_tile_kernels` 取 `['is_cuda_tile_available']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/__init__.py#L78)

<a id="rule-12cb8fb6c16dd"></a> `mha`。tile 配置 `cacheVTileSeqLen` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L104)

<a id="rule-f8faf5977f338"></a> `mha`。tile 配置 `cacheVTileSeqLen` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L108)

<a id="rule-585df83808efe"></a> `mha`。tile 配置 `cacheVTileSeqLen` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L112)

<a id="rule-5cff8bc99f967"></a> `gdn_decode`。tile 配置 `get_tile_v_mtp` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L104)

<a id="rule-a45a65ba3548c"></a> `__init__`。tile 配置 `get_tile_v_mtp` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/__init__.py#L56)

<a id="rule-a6e0fe8e0f090"></a> `launch_templates`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L91)

<a id="rule-886944ed85245"></a> `launch_templates`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L332)

<a id="rule-56e482a9e6618"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L883)

<a id="rule-d494aca9b552b"></a> `flash_attn_mma_share_kv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L891)

<a id="rule-1f18f310ca7df"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L895)

<a id="rule-ae031d187d630"></a> `flash_attn_mma_share_kv_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L903)

<a id="rule-72d8e8dfb943f"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L786)

<a id="rule-305a543d52d0c"></a> `flash_attn_mma_share_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L794)

<a id="rule-59b5744e64eba"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L795)

<a id="rule-87a82da335d17"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L803)

<a id="rule-deb995c0ed377"></a> `flash_attn_mma_split_q`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L713)

<a id="rule-47d21e323ec40"></a> `flash_attn_mma_tiling_qk`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L873)

<a id="rule-4479e445546e1"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L881)

<a id="rule-0f13b03333262"></a> `flash_attn_mma_tiling_qkv`。tile 配置 `kMmaTileHeadDimV` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L811)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
