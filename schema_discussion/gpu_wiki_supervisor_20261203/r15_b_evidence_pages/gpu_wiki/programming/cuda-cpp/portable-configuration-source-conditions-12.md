# PORTABLE · 内核配置如何取值（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4e464eab942c3"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L166)

<a id="rule-6eacc2badb61d"></a> `flash_attn_mma_tiling_qk_swizzle_q`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L252)

<a id="rule-94d11dd2c29bb"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L252)

<a id="rule-5b125ac67fffa"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L252)

<a id="rule-db4348104a113"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L251)

<a id="rule-6ef41a4fe97b4"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L219)

<a id="rule-b26765e10a8f1"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L251)

<a id="rule-80bb7c82825ed"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L219)

<a id="rule-91e86f2efd541"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L249)

<a id="rule-851371f30827c"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L249)

<a id="rule-cfb5d1baf764e"></a> `catch2_test_warp_load`。warp 配置 `warp_id` 取 `linear_tid / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L31)

<a id="rule-431ea1c3ea6b5"></a> `catch2_test_warp_store`。warp 配置 `warp_id` 取 `tid / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L34)

<a id="rule-08107243cd930"></a> `ffpa_attn_fwd`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_fwd.cuh#L828)

<a id="rule-ae70126a0b61e"></a> `flash_attn_mma_share_kv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L107)

<a id="rule-90c1279a82706"></a> `flash_attn_mma_share_kv_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L108)

<a id="rule-3ea7527948012"></a> `flash_attn_mma_share_qkv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L107)

<a id="rule-bcd6c5b15fe98"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L108)

<a id="rule-333c81b455812"></a> `flash_attn_mma_split_kv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L63)

<a id="rule-de13e5e2bd05e"></a> `flash_attn_mma_split_q`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L87)

<a id="rule-e378bf5a44ddb"></a> `flash_attn_mma_tiling_qk`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L113)

<a id="rule-43b6e5642f5ac"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L114)

<a id="rule-ad0ae343f7e62"></a> `flash_attn_mma_tiling_qkv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L112)

<a id="rule-7865e883baf26"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L113)

<a id="rule-153cb94cde880"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L108)

<a id="rule-22f1efc0999db"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L109)

<a id="rule-76b9aebdaa347"></a> `flash_attn_mma_share_qkv_Os2g`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L103)

<a id="rule-e4a40a8ae7e87"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L114)

<a id="rule-93da21c6b5c61"></a> `flash_attn_mma_share_kv_swizzle_q`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L166)

<a id="rule-5d8d4946324d7"></a> `flash_attn_mma_share_kv_swizzle_qk`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L166)

<a id="rule-46d81dffa93f8"></a> `flash_attn_mma_share_kv_swizzle_qkv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L166)

<a id="rule-9e61ea605388f"></a> `flash_attn_mma_share_qkv_swizzle_q`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L166)

<a id="rule-5c7da1f30e656"></a> `flash_attn_mma_share_qkv_swizzle_qk`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L166)

<a id="rule-6e70886897517"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L164)

<a id="rule-8049a53f2d551"></a> `flash_attn_mma_tiling_qk_swizzle_q`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L250)

<a id="rule-299b5a1f9bd14"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L250)

<a id="rule-af8b35ca57e78"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L250)

<a id="rule-7b9a26ebe1a8a"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L249)

<a id="rule-42e7b39a9eb9c"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L217)

<a id="rule-7648c0c02a70d"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L249)

<a id="rule-de5dd557a847e"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L217)

<a id="rule-17ab010aeb89d"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L247)

<a id="rule-0c7969e053efb"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L247)

<a id="rule-ffb100842af85"></a> `hgemm_mma`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L182)

<a id="rule-850a23583cbdd"></a> `hgemm_mma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L145)

<a id="rule-f8e271c325d5a"></a> `hgemm_mma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L362)

<a id="rule-186e0700e44fb"></a> `hgemm_mma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L664)

<a id="rule-e31dcbb5352ee"></a> `hgemm_mma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1087)

<a id="rule-a92f58d960d3b"></a> `hgemm_mma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1491)

<a id="rule-3bc618df06c9b"></a> `hgemm_mma_stage_tn`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L148)

<a id="rule-4e890fdcedba3"></a> `hgemm_mma_stage_swizzle`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L201)

<a id="rule-1c77224596b5e"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L224)

<a id="rule-df4b8988eb465"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L228)

<a id="rule-3f40ad19a1591"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L233)

<a id="rule-ea18ddde3cd83"></a> `hgemm_wmma`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L98)

<a id="rule-99cc0465d4a3d"></a> `hgemm_wmma`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L179)

<a id="rule-e13dff963d372"></a> `hgemm_wmma`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L292)

<a id="rule-db5535830bf02"></a> `hgemm_wmma`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L468)

<a id="rule-90b80f3b5b108"></a> `hgemm_wmma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L82)

<a id="rule-68412e03cceba"></a> `hgemm_wmma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L309)

<a id="rule-88d32f6460e16"></a> `hgemm_wmma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L533)

<a id="rule-14e45e26f7a97"></a> `hgemm_wmma_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L758)

<a id="rule-d623684dcb761"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L92)

<a id="rule-46ae54d4348f8"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L298)

<a id="rule-806eae8c9671c"></a> `hgemm_mma_swizzle`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L182)

<a id="rule-f602e20b077dc"></a> `hgemm_mma_swizzle`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L415)

<a id="rule-a09194ad6224b"></a> `hgemm_mma`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L184)

<a id="rule-485bdc938645f"></a> `hgemm_mma_stage`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L147)

<a id="rule-ed104b0e740b2"></a> `hgemm_mma_stage`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L364)

<a id="rule-09a9eefa058c6"></a> `hgemm_mma_stage`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L666)

<a id="rule-5e2f75009ef57"></a> `hgemm_mma_stage`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1089)

<a id="rule-29a76068e4b7d"></a> `hgemm_mma_stage`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1493)

<a id="rule-bb76c55286db4"></a> `hgemm_mma_stage_tn`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L150)

<a id="rule-402184614206d"></a> `hgemm_mma_stage_swizzle`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L203)

<a id="rule-c24869824f56b"></a> `hgemm_mma_stage_tn_swizzle`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L226)

<a id="rule-266309155e7c0"></a> `hgemm_mma_stage_tn_swizzle_x2`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L230)

<a id="rule-73cb12da96beb"></a> `hgemm_mma_stage_tn_swizzle_x4`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L235)

<a id="rule-a0ecc44f24942"></a> `hgemm_mma_swizzle`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L184)

<a id="rule-2209c33721eb4"></a> `hgemm_mma_swizzle`。warp 配置 `warp_m` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L417)

<a id="rule-86653de4425a5"></a> `hgemm_wmma`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L100)

<a id="rule-898f7f29398d9"></a> `hgemm_wmma`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L181)

<a id="rule-562eb658f6103"></a> `hgemm_wmma`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L294)

<a id="rule-2e23e974c3949"></a> `hgemm_wmma_stage`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L83)

<a id="rule-6abc9ac457644"></a> `hgemm_wmma_stage`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L310)

<a id="rule-739c7398cff50"></a> `hgemm_wmma_stage`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L759)

<a id="rule-13f09cc14f57e"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L93)

<a id="rule-58881bc7bf5e1"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_m` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L299)

<a id="rule-dde287545a5fb"></a> `hgemm_wmma`。warp 配置 `warp_m` 取 `warp_id / 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L470)

<a id="rule-921b9e26eeefd"></a> `hgemm_wmma_stage`。warp 配置 `warp_m` 取 `warp_id / 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L534)

<a id="rule-6586299c16431"></a> `hgemm_wmma`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L101)

<a id="rule-91e6a04ad1c16"></a> `hgemm_wmma`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L182)

<a id="rule-7829edb83cd82"></a> `hgemm_wmma`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L295)

<a id="rule-0099a42028ca7"></a> `hgemm_wmma_stage`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L84)

<a id="rule-7b9ff39b186d6"></a> `hgemm_wmma_stage`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L311)

<a id="rule-025cd83b067e9"></a> `hgemm_wmma_stage`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L760)

<a id="rule-415529c808549"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L94)

<a id="rule-7a7b350581f40"></a> `sgemm_wmma_tf32_stage`。warp 配置 `warp_n` 取 `warp_id % 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_wmma_tf32_stage.cu#L300)

<a id="rule-c241eb6df8e71"></a> `hgemm_wmma`。warp 配置 `warp_n` 取 `warp_id % 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma.cu#L471)

<a id="rule-c92c15d1a6676"></a> `hgemm_wmma_stage`。warp 配置 `warp_n` 取 `warp_id % 4`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wmma/hgemm_wmma_stage.cu#L535)

<a id="rule-f2c849aa014bc"></a> `hgemm_mma`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma.cu#L185)

<a id="rule-5fa4c0021e164"></a> `hgemm_mma_stage`。warp 配置 `warp_n` 取 `warp_id / 2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L148)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
