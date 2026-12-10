# PORTABLE · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-598dfc0a8a2d1"></a> `flash_attn_mma_share_qkv_Os2g`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L762)

<a id="rule-6ac2be26412f4"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L813)

<a id="rule-28ac4f8cedca0"></a> `flash_attn_mma_share_kv_swizzle_q`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L949)

<a id="rule-b1ceb1decb1ff"></a> `flash_attn_mma_share_kv_swizzle_qk`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L963)

<a id="rule-6e92f4531add7"></a> `flash_attn_mma_share_kv_swizzle_qkv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L982)

<a id="rule-84c3a4e18ec74"></a> `flash_attn_mma_share_qkv_swizzle_q`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L839)

<a id="rule-3f2700b8c0933"></a> `flash_attn_mma_share_qkv_swizzle_qk`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L853)

<a id="rule-05caf2313b6b2"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L864)

<a id="rule-f4f98a3e45afb"></a> `flash_attn_mma_tiling_qk_swizzle_q`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1004)

<a id="rule-00475ea6a9641"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1005)

<a id="rule-5f9c316aba24e"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L986)

<a id="rule-7fcf885397f35"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L943)

<a id="rule-4d234e944161c"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L918)

<a id="rule-7094192e3af01"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L946)

<a id="rule-561812f51eaaf"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L921)

<a id="rule-b5b78f2ac9bab"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L947)

<a id="rule-d4fcd8f4039b4"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L954)

<a id="rule-b607621009add"></a> `launch_templates`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L90)

<a id="rule-02ae0b6f11061"></a> `launch_templates`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L326)

<a id="rule-fadf994569b2f"></a> `flash_attn_mma_share_kv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L874)

<a id="rule-56d3fddc31597"></a> `flash_attn_mma_share_kv_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L886)

<a id="rule-e47e51f8513d0"></a> `flash_attn_mma_share_qkv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L777)

<a id="rule-b1effd0016c23"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L786)

<a id="rule-f61bdaba18591"></a> `flash_attn_mma_split_kv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L830)

<a id="rule-011a7b387e133"></a> `flash_attn_mma_split_q`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L708)

<a id="rule-d62e33076c624"></a> `flash_attn_mma_tiling_qk`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L868)

<a id="rule-7d639e488dd86"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L876)

<a id="rule-f009f69f4166d"></a> `flash_attn_mma_tiling_qkv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L806)

<a id="rule-9249b4fc2280a"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L814)

<a id="rule-5f45722996d6d"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L870)

<a id="rule-3c115bf852e57"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L771)

<a id="rule-1ee3ed448692a"></a> `flash_attn_mma_share_qkv_Os2g`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L763)

<a id="rule-637b6c79f5b71"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L814)

<a id="rule-ec11a742672e1"></a> `flash_attn_mma_share_kv_swizzle_q`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L950)

<a id="rule-da248744cdc53"></a> `flash_attn_mma_share_kv_swizzle_qk`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L964)

<a id="rule-268355240ac5c"></a> `flash_attn_mma_share_kv_swizzle_qkv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L983)

<a id="rule-50fa694d824f9"></a> `flash_attn_mma_share_qkv_swizzle_q`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L840)

<a id="rule-76076acd01163"></a> `flash_attn_mma_share_qkv_swizzle_qk`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L854)

<a id="rule-75965e22a46cb"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L865)

<a id="rule-6abb857887c52"></a> `flash_attn_mma_tiling_qk_swizzle_q`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1005)

<a id="rule-3650e0c9d0aeb"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1006)

<a id="rule-84a385f57fa17"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L987)

<a id="rule-23d0411abdb9d"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L944)

<a id="rule-5e62345daa07d"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L919)

<a id="rule-acb0c5eb42a8b"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L947)

<a id="rule-8b92450e589f6"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L922)

<a id="rule-e9fc15e963d0a"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L948)

<a id="rule-669444d8190dd"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomN` 取 `8`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L955)

<a id="rule-42294667dd863"></a> `hgemm_mma_stage_tn_cute`。MMA 组织 `kMmaEURepeatK` 取 `1`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L256)

<a id="rule-3f14814e740e0"></a> `hgemm_mma_stage_tn_cute`。MMA 组织 `kMmaEURepeatM` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L254)

<a id="rule-9cf67f30deeba"></a> `hgemm_mma_stage_tn_cute`。MMA 组织 `kMmaEURepeatN` 取 `2`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L255)

<a id="rule-e1f6697380766"></a> `hgemm_mma_stage`。MMA 组织 `s_a_mma_k_store_offset` 取 `K_STAGE * BM * (BK + A_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L660)

<a id="rule-1ca9b4d5fc2c9"></a> `hgemm_mma_stage`。MMA 组织 `s_a_mma_k_store_offset` 取 `K_STAGE * BM * (BK + A_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1083)

<a id="rule-ab2b7e1958eac"></a> `hgemm_mma_stage`。MMA 组织 `s_a_mma_k_store_offset` 取 `K_STAGE * BM * (BK + A_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1487)

<a id="rule-5b4e0c5c4122b"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `s_a_mma_k_store_offset` 取 `K_STAGE * BM * (BK + A_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L197)

<a id="rule-60aea2090e789"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `s_a_mma_k_store_offset` 取 `K_STAGE * BM * (BK + A_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L224)

<a id="rule-f0a2fe5cd0564"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `s_a_mma_k_store_offset` 取 `K_STAGE * BM * (BK + A_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L229)

<a id="rule-ef17966a00af0"></a> `hgemm_mma_stage`。MMA 组织 `s_b_mma_k_store_offset` 取 `K_STAGE * BK * (BN + B_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L661)

<a id="rule-0c6dbf6732269"></a> `hgemm_mma_stage`。MMA 组织 `s_b_mma_k_store_offset` 取 `K_STAGE * BK * (BN + B_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1084)

<a id="rule-675e3b31ae7fc"></a> `hgemm_mma_stage`。MMA 组织 `s_b_mma_k_store_offset` 取 `K_STAGE * BK * (BN + B_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1488)

<a id="rule-4471cd5750b3e"></a> `hgemm_mma_stage_swizzle`。MMA 组织 `s_b_mma_k_store_offset` 取 `K_STAGE * BK * (BN + B_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L198)

<a id="rule-697990aa5ddf5"></a> `hgemm_mma_stage_tn_swizzle_x2`。MMA 组织 `s_b_mma_k_store_offset` 取 `K_STAGE * BN * (BK + B_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L225)

<a id="rule-63cb31ce3eecf"></a> `hgemm_mma_stage_tn_swizzle_x4`。MMA 组织 `s_b_mma_k_store_offset` 取 `K_STAGE * BN * (BK + B_PAD)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L230)

<a id="rule-b50ceaf9b5f35"></a> `example_gemm_trace`。cluster 配置 `(CLUSTER_M, CLUSTER_N)` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/examples/example_gemm_trace.py#L17)

<a id="rule-654e55b39f33e"></a> `test_gemm_256x512`。cluster 配置 `(CLUSTER_M, CLUSTER_N)` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L20)

<a id="rule-66f7946fa0548"></a> `test_sampler`。cluster 配置 `CLUSTER_VOCAB_SIZES` 取 `[120832]`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L29)

<a id="rule-4279ad30180ab"></a> `cutlass_library`。cluster 配置 `DynamicClusterShape` 取 `[0, 0, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1234)

<a id="rule-572fc972ee318"></a> `library`。cluster 配置 `DynamicClusterShape` 取 `[0, 0, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1085)

<a id="rule-5a55e289038c4"></a> `library`。cluster 配置 `DynamicClusterShape` 取 `[0, 0, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1341)

<a id="rule-d3635f5187ed2"></a> `library`。cluster 配置 `DynamicClusterShape` 取 `[0, 0, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1426)

<a id="rule-1c49a77e7292f"></a> `library`。cluster 配置 `DynamicClusterShape` 取 `[0, 0, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1426)

<a id="rule-52aa2481da3e1"></a> `library`。cluster 配置 `DynamicClusterShape` 取 `[0, 0, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1450)

<a id="rule-b6ec07f39c65a"></a> `gemm_base`。cluster 配置 `_SM100_CLUSTER_SHAPE_MN_CANDIDATES` 取 `[(1, 1), (1, 2), (1, 4), (2, 1), (2, 2), (2, 4), (4, 1), (4, 2), (4, 4)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4392)

<a id="rule-751fbc481f7a2"></a> `gemm_base`。cluster 配置 `_SM100_DEFAULT_CLUSTER_SHAPE_MN` 取 `(1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4405)

<a id="rule-1d720727c815f"></a> `launch`。cluster 配置 `__has_cluster_level` 取 `_Hierarchy::has_level(cluster)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/launch.h#L93)

<a id="rule-448029741eed4"></a> `operation`。cluster 配置 `_supports_cluster_launch` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/operation.py#L40)

<a id="rule-6c2714ffee94e"></a> `operation`。cluster 配置 `_supports_cluster_launch` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/operation.py#L39)

<a id="rule-a97929c7c468a"></a> `operation`。cluster 配置 `_supports_cluster_launch` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/operation.py#L39)

<a id="rule-c05198d40a5c0"></a> `flashinfer_fast_topk_clusters_binding`。cluster 配置 `n_clusters` 取 `static_cast<int>(num_clusters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L45)

<a id="rule-e8594587fd1cc"></a> `flashinfer_fast_topk_clusters_binding`。cluster 配置 `n_clusters` 取 `static_cast<int>(num_clusters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L100)

<a id="rule-15ec44c82bf78"></a> `flashinfer_fast_topk_clusters_binding`。cluster 配置 `n_clusters` 取 `static_cast<int>(num_clusters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L140)

<a id="rule-aeb4e104d930d"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6756)

<a id="rule-080ef4bd273b8"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6777)

<a id="rule-d5ef7906e4860"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6777)

<a id="rule-1b113902d7c4d"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6777)

<a id="rule-14651dacf35d3"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6651)

<a id="rule-d16d560717e1b"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6777)

<a id="rule-940e452042638"></a> `generator`。cluster 配置 `sm100_cluster_shape_1sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6777)

<a id="rule-143ba5ef5ec96"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6761)

<a id="rule-155ed5475a06c"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6782)

<a id="rule-e130aef9e2823"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6782)

<a id="rule-b2475b1508ea7"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6782)

<a id="rule-6efa3c4d8f8a8"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6656)

<a id="rule-36fab7eb16864"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6782)

<a id="rule-bacd3c76935a3"></a> `generator`。cluster 配置 `sm100_cluster_shape_2sm` 取 `[[4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6782)

<a id="rule-00adc4de8539e"></a> `cutlass_library`。tile 调度方式 `TileSchedulerSuffixes` 取 `{TileSchedulerType.Default: '', TileSchedulerType.Persistent: '', TileSchedulerType.StreamK: '_stream_k'}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L843)

<a id="rule-9f412f8f6395d"></a> `library`。tile 调度方式 `TileSchedulerSuffixes` 取 `{TileSchedulerType.Default: '', TileSchedulerType.Persistent: '', TileSchedulerType.StreamK: '_stream_k'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L721)

<a id="rule-9017323b2a0c1"></a> `library`。tile 调度方式 `TileSchedulerSuffixes` 取 `{TileSchedulerType.Default: '', TileSchedulerType.Persistent: '', TileSchedulerType.StreamK: '_stream_k'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L972)

<a id="rule-044fdf89c865e"></a> `library`。tile 调度方式 `TileSchedulerSuffixes` 取 `{TileSchedulerType.Default: '', TileSchedulerType.Persistent: '', TileSchedulerType.StreamK: '_stream_k'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1047)

<a id="rule-88d9ec8c214bb"></a> `library`。tile 调度方式 `TileSchedulerSuffixes` 取 `{TileSchedulerType.Default: '', TileSchedulerType.Persistent: '', TileSchedulerType.StreamK: '_stream_k'}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1047)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
