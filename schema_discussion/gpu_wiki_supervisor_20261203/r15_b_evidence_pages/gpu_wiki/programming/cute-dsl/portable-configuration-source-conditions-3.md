# PORTABLE · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-04ab2ec048e06"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L822)

<a id="rule-d472cbb8b8aef"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(2, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L209)

<a id="rule-ea4ab8b091958"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。tile 配置 `mma_qk_tiler_k` 取 `self.rope_dim * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L216)

<a id="rule-804c2abc05095"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。tile 配置 `self.mma_pv_tiler` 取 `(self.mma_pv_tiler_mn[0], self.mma_pv_tiler_mn[1], self.mma_qk_tiler[1] * self.mma_qk_tiler[2] // self.mma_pv_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L227)

<a id="rule-30ebeb029846c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。tile 配置 `self.mma_qk_rope_tiler` 取 `(self.mma_qk_tiler_mn[0], self.mma_qk_tiler_mn[1], self.rope_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L222)

<a id="rule-a2ae30bdc4629"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。tile 配置 `self.mma_qk_tiler` 取 `(self.mma_qk_tiler_mn[0], self.mma_qk_tiler_mn[1], mma_qk_tiler_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L217)

<a id="rule-b5b8a8eae7bb5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 数 `self.num_compute_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L214)

<a id="rule-53b34e0e7ff23"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 数 `self.num_total_compute_warps` 取 `self.num_compute_warps + len(self.second_compute_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L250)

<a id="rule-fae5e90f8ae9a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 数 `self.warps_in_n` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L213)

<a id="rule-e7155fb6da223"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.compute_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L242)

<a id="rule-e4fc33dc24339"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.correction_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L243)

<a id="rule-8f47cb9014dfa"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.load_tma_k_warp_id` 取 `9`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L245)

<a id="rule-5c676dfabbb6f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.load_tma_v_warp_id` 取 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L246)

<a id="rule-d535730975a26"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.mma_pv_warp_id` 取 `11`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L247)

<a id="rule-0c04a578e1ae1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.mma_qk_warp_id` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L244)

<a id="rule-1672261a4c7ce"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。warp 配置 `self.second_compute_warp_ids` 取 `(12, 13, 14, 15)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L249)

<a id="rule-c416b184eeea5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L215)

<a id="rule-9b6cd78be8049"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。MMA 组织 `self.mma_o_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L336)

<a id="rule-7a5ebab2a8e08"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。MMA 组织 `self.mma_s_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L333)

<a id="rule-da36a82a0d149"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。MMA 组织 `self.p_mma_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L334)

<a id="rule-8c19f7259d774"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`。tile 配置 `cta_pv_tiler` 取 `(self.mma_pv_tiler[0] // self.cluster_shape_mnk[0], self.mma_pv_tiler[1], self.mma_pv_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3371)

<a id="rule-25a0c23cde50c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。tile 配置 `first_mask_tile_idx` 取 `k_tile_total - mask_tile_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2557)

<a id="rule-fa6e5ccb49aef"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。tile 配置 `is_local_last_tile` 取 `False if cutlass.const_expr(common_params.mAccO is None) else k_tile_count == 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2562)

<a id="rule-62db92879ed52"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2589)

<a id="rule-8668071b39025"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2625)

<a id="rule-3b32a5d55f70c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。计数 `mask_tile_count` 取 `(self.seq_len_q - 2 + tile_n - 1) // tile_n + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2552)

<a id="rule-abcf4b0f79e94"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。分支 `cutlass.const_expr(is_second_compute_warp)`。计数 `k_tile_count` 取 `k_tile_count // 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2533)

<a id="rule-0d9092e6482a6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`。分支 `非（cutlass.const_expr(is_second_compute_warp)）`。计数 `k_tile_count` 取 `(k_tile_count + 1) // 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2535)

<a id="rule-cfbb9a298b72e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.correction`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2698)

<a id="rule-37fb22c75f6a2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`。tile 配置 `cta_pv_tiler` 取 `(self.mma_pv_tiler[0] // self.cluster_shape_mnk[0], self.mma_pv_tiler[1], self.mma_pv_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3631)

<a id="rule-4b04cb5b41bed"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v_one_k_tile`。tile 配置 `page_per_tile` 取 `self.mma_pv_tiler[2] * self.iterations_pv_k // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2127)

<a id="rule-b371e84065a5a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_o_pipeline`。线程布局 `consumer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids) * self.cluster_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3856)

<a id="rule-6d6e26471bcc2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_s_pipeline`。线程布局 `consumer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids) * self.cluster_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3757)

<a id="rule-7606fba697d05"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_cor_pipeline`。线程布局 `producer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3822)

<a id="rule-61f6f564bfea7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_mma_pipeline`。线程布局 `producer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids) * self.cluster_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3789)

<a id="rule-8513a2bc3dadb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`。尺寸 `page_tile_size` 取 `min(self.page_size, cta_mn) if is_k_load else min(self.page_size, mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L901)

<a id="rule-9cfece571d6cb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`。tile 配置 `cta_qk_tiler` 取 `(self.mma_qk_tiler[0] // self.cluster_shape_mnk[0], self.mma_qk_tiler[1], self.mma_qk_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3010)

<a id="rule-cb82393fd329b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1042)

<a id="rule-f4b6c119dd9ab"></a> `BlackwellMultiLatentAttentionForward.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L233)

<a id="rule-4b5f500443d8b"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L358)

<a id="rule-4939cb472d44c"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L234)

<a id="rule-d018950b8f307"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L362)

<a id="rule-d515a8a24dedd"></a> `BlockInfo.get_m_block_min_max`。块配置 `m_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L60)

<a id="rule-6bacda36218be"></a> `BlockInfo.get_m_block_min_max`。块配置 `m_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_info.py#L60)

<a id="rule-84912d1832801"></a> `BlockInfo.get_m_block_min_max`。块配置 `m_block_min` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/block_info.py#L69)

<a id="rule-ead98a092621f"></a> `BlockInfo.get_n_block_k_new_min_max`。块配置 `n_block_new_max` 取 `cute.ceil_div(idx_k_new_max, self.tile_n) if idx_k_new_max > idx_k_new_min else n_block_new_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L97)

<a id="rule-58a55032148d1"></a> `BlockInfo.get_n_block_k_new_min_max`。块配置 `n_block_new_max` 取 `cute.ceil_div(idx_k_new_max, self.tile_n) if idx_k_new_max > idx_k_new_min else n_block_new_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_info.py#L97)

<a id="rule-86a45fbc4a98e"></a> `BlockInfo.get_n_block_k_new_min_max`。块配置 `n_block_new_min` 取 `idx_k_new_min // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L96)

<a id="rule-072398aea2ab6"></a> `BlockInfo.get_n_block_k_new_min_max`。块配置 `n_block_new_min` 取 `idx_k_new_min // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_info.py#L96)

<a id="rule-8eae7414ba889"></a> `BlockInfo.get_n_block_min_max`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L39)

<a id="rule-3855ee80fc5b4"></a> `BlockInfo.get_n_block_min_max`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_info.py#L39)

<a id="rule-8f2e0378ad87d"></a> `BlockInfo.get_n_block_min_max`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/block_info.py#L55)

<a id="rule-4e2cdbd03d35c"></a> `BlockInfo.get_n_block_min_max`。分支 `cutlass.const_expr(self.is_split_kv)`。块配置 `n_block_min` 取 `n_block_min + split_idx * num_n_blocks_per_split`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L53)

<a id="rule-a40f8a3b8b6db"></a> `BlockInfo.get_n_block_min_max`。分支 `cutlass.const_expr(self.is_split_kv)`。块配置 `n_block_min` 取 `n_block_min + split_idx * num_n_blocks_per_split`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_info.py#L53)

<a id="rule-d353b8c191ebe"></a> `BlockInfo.get_n_block_min_max`。分支 `cutlass.const_expr(self.is_split_kv)`。块配置 `num_n_blocks_per_split` 取 `Int32(0) if n_block_max <= n_block_min else (n_block_max - n_block_min + num_splits - 1) // num_splits`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L48)

<a id="rule-047c9f9ad1224"></a> `BlockInfo.get_n_block_min_max`。分支 `cutlass.const_expr(self.is_split_kv)`。块配置 `num_n_blocks_per_split` 取 `Int32(0) if n_block_max <= n_block_min else (n_block_max - n_block_min + num_splits - 1) // num_splits`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_info.py#L48)

<a id="rule-e496c276c87a9"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(not self.is_varlen_q)`。块配置 `total_m_blocks` 取 `batch_size * num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L86)

<a id="rule-7cb0b7b5ab6bc"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(self.use_fast_sampling)`。warp 数 `self.num_warps` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L70)

<a id="rule-8b2308479b947"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(self.use_fast_sampling)`。warp 数 `self.num_warps` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L96)

<a id="rule-d3a892c2fb3b4"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(self.use_fast_sampling)`。线程数 `num_threads` 取 `5`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L69)

<a id="rule-7a41b8ce88292"></a> `BlockSparsityKernel.__call__`。分支 `const_expr(self.use_fast_sampling)`。线程数 `num_threads` 取 `5`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L95)

<a id="rule-91bd5e7b16681"></a> `BlockSparsityKernel.__call__`。分支 `非（const_expr(self.use_fast_sampling)）`。warp 数 `self.num_warps` 取 `(num_threads + 32 - 1) // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L73)

<a id="rule-e3b7cfc7d2ca6"></a> `BlockSparsityKernel.__call__`。分支 `非（const_expr(self.use_fast_sampling)）`。warp 数 `self.num_warps` 取 `(num_threads + 32 - 1) // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L99)

<a id="rule-e662d2839aae8"></a> `BlockSparsityKernel.kernel`。块配置 `global_m_block` 取 `seqlen.m_block_offset + m_block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L177)

<a id="rule-16b3de71bd7bb"></a> `BlockSparsityKernel.kernel`。块配置 `num_n_blocks` 取 `(seqlen_k + self.tile_mn[1] - 1) // self.tile_mn[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L179)

<a id="rule-2c3b3359a36bc"></a> `BlockSparsityKernel.kernel`。分支 `非（const_expr(not self.is_varlen_q)）`。块配置 `m_block` 取 `global_m_block - mCuTotalMBlocks[batch_idx]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L172)

<a id="rule-d6a213c3365ae"></a> `BlockSparsityKernel.kernel`。分支 `非（const_expr(self.use_fast_sampling)）`。线程布局 `q_idx_thread` 取 `m_base + tidx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L198)

<a id="rule-7500102ac3476"></a> `BlockSparsityKernel.kernel`。分支 `非（const_expr(self.use_fast_sampling)）；lane_id == 0`。缓冲区 `reduction_buffer[warp_idx, 0]` 取 `Int8(1) if warp_has_unmasked_mask else Int8(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L239)

<a id="rule-95997b48046e5"></a> `BlockSparsityKernel.kernel`。分支 `非（const_expr(self.use_fast_sampling)）；lane_id == 0`。缓冲区 `reduction_buffer[warp_idx, 0]` 取 `Int8(1) if warp_unmasked else Int8(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L289)

<a id="rule-61c0db705bd07"></a> `BlockSparsityKernel.kernel`。分支 `非（const_expr(self.use_fast_sampling)）；lane_id == 0`。缓冲区 `reduction_buffer[warp_idx, 1]` 取 `Int8(1) if warp_has_masked_mask else Int8(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L240)

<a id="rule-c3f44c58e7ad0"></a> `BlockSparsityKernel.kernel`。分支 `非（const_expr(self.use_fast_sampling)）；lane_id == 0`。缓冲区 `reduction_buffer[warp_idx, 1]` 取 `Int8(1) if warp_masked else Int8(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L290)

<a id="rule-f3998b5aec24c"></a> `BoundMMA.acc`。分支 `self.swap_AB`。几何形状 `shape` 取 `(shape[1], shape[0], *shape[2:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L483)

<a id="rule-56e1c225e1e30"></a> `BoundMMA.acc`。分支 `shape is None`。几何形状 `shape` 取 `(self.M, self.N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L481)

<a id="rule-4b2ce8af6af05"></a> `BoundMMA.fn_zero_init`。分支 `self.swap_AB`。几何形状 `shape` 取 `(shape[1], shape[0])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L518)

<a id="rule-ae87fc5ad6de3"></a> `BoundMMA.fn_zero_init`。分支 `shape is None`。几何形状 `shape` 取 `(self.M, self.N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L516)

<a id="rule-8bdf59d0b4c74"></a> `BoundMMASm100.t2r_C`。tile 配置 `(tile_m, tile_n)` 取 `(cute.size(tAcc.shape, mode=[0]), cute.size(tAcc.shape, mode=[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L638)

<a id="rule-66c498947d737"></a> `BoundMMASm100.t2r_C`。tile 配置 `atom_tile` 取 `epi_tile if const_expr(epi_tile is not None) else (tile_m, num_cols)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L640)

<a id="rule-9ad28ac02f9e9"></a> `BoundMMASm100.t2r_C`。坐标布局 `copy_layout` 取 `LayoutEnum.COL_MAJOR if const_expr(transpose) else LayoutEnum.ROW_MAJOR`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L637)

<a id="rule-f62e3082c9c6e"></a> `ChunkedLinearCrossEntropyFunction.forward`。缩放项 `loss_scale` 取 `None if reduction == 'sum' else 1.0 / (target != ignore_index).sum().float()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear_cross_entropy.py#L139)

<a id="rule-0bc7c4269f9f1"></a> `ColVecReduce.end_loop`。分支 `const_expr(epi_coord[1] == epi_tile_shape[1] - 1)`。tile 配置 `limit_n_tiles` 取 `param.shape[2] if not varlen_manager.varlen_m else param.shape[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L964)

<a id="rule-c961e5af5e5c1"></a> `ColVecReduce.end_loop`。分支 `const_expr(epi_coord[1] == epi_tile_shape[1] - 1)`。tile 配置 `tiled_copy` 取 `tiled_copy_t2r if tiled_copy_t2r is not None else tiled_copy_r2s`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L903)

<a id="rule-05f162c4cca6a"></a> `CorrectionRole.__init__`。tile 配置 `self.epi_tile` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L75)

<a id="rule-c29b66a72a870"></a> `CorrectionRole.__init__`。坐标布局 `self.o_layout` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L74)

<a id="rule-4e826f0316208"></a> `CorrectionRole.epilog`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L205)

<a id="rule-d29fe66a64c97"></a> `CorrectionRole.epilog`。几何形状 `pv_tiled_mma_shape` 取 `(self.pv_mma_tiler[0], self.pv_mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L184)

<a id="rule-fd8d0e50a009e"></a> `CorrectionRole.epilog`。尺寸 `corr_tile_size` 取 `32 * 8 // self.o_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L191)

<a id="rule-9bcd541263bba"></a> `CorrectionRole.epilog`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.correction_warp_ids))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L203)

<a id="rule-392426f23348e"></a> `CorrectionRole.epilog`。缩放项 `scale_rcp_d` 取 `scale / d if not self.has_logits_transform else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L232)

<a id="rule-f03b548f77db6"></a> `CorrectionRole.rescale`。几何形状 `pv_tiled_mma_shape` 取 `(self.pv_mma_tiler[0], self.pv_mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L96)

<a id="rule-a67dcfb5c18e6"></a> `CorrectionRole.rescale`。尺寸 `corr_tile_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L103)

<a id="rule-a1d7fd0b2138e"></a> `CorrectionRole.rescale`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.correction_warp_ids))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L126)

<a id="rule-e9f887fc40de0"></a> `CorrectionRole.run`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.correction_warp_ids))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L320)

<a id="rule-707dffbba5e48"></a> `CorrectionRole.run`。分支 `not continue_cond`。缩放项 `scale_` 取 `scale_softmax_log2 * (tTMEM_LOAD_VECrS[0] - tTMEM_LOAD_VECrS[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L379)

<a id="rule-444a57ca968cd"></a> `CorrectionRole.run`。分支 `not continue_cond`。缩放项 `scale_` 取 `scale_softmax_log2 * (tTMEM_LOAD_VECrS[0] - tTMEM_LOAD_VECrS[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L396)

<a id="rule-b6a950d47d7ba"></a> `CpasyncGatherKVManager.create`。数据类型 `dtype_bytes` 取 `dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L80)

<a id="rule-ca73c7537736b"></a> `CpasyncGatherKVManager.create`。线程布局 `topk_indices_per_thread` 取 `tile_n // num_threads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L102)

<a id="rule-a277dd67531fa"></a> `CpasyncGatherKVManager.create`。线程数 `gmem_threads_per_row` 取 `gmem_k_block_size // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L88)

<a id="rule-362bef2b862f8"></a> `CpasyncGatherKVManager.load_X`。tile 配置 `cta_tile_n` 取 `self.tile_n if const_expr(transpose) else self.tile_n // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L228)

<a id="rule-4daebc680c0ef"></a> `CrossEntropy._set_cluster_n`。cluster 配置 `max_cluster` 取 `8 if arch.major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L54)

<a id="rule-a94b6ad82816b"></a> `CrossEntropy._set_cluster_n`。分支 `arch < Arch.sm_90`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L51)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
