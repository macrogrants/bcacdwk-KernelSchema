# PORTABLE · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-92f939144415a"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）`。缩放项 `inv_scale` 取 `fp8_e4m3_to_f32_and_rcp(scale_fp8_u32) * global_scale_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L669)

<a id="rule-e60b0e09104c3"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）`。缩放项 `scale_float` 取 `global_scale_val * max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L663)

<a id="rule-8e35d68ab4d0b"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L678)

<a id="rule-7ce39d7db29d9"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L679)

<a id="rule-b7e2141206613"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.output_both_sf_layouts)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L680)

<a id="rule-300be96fe5f3d"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L694)

<a id="rule-51be23a8a1211"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L695)

<a id="rule-3bc9b30fe01fd"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L696)

<a id="rule-102ddf04ee46f"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L766)

<a id="rule-009dfc89aa8b5"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L767)

<a id="rule-095f6c81b38b1"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.output_both_sf_layouts)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L768)

<a id="rule-96287daa83fe8"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；cutlass.const_expr(self.scale_format == 'ue8m0')`。缩放项 `scale_float` 取 `max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L746)

<a id="rule-761bd4f00e7d5"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L782)

<a id="rule-e3f626edebe60"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L783)

<a id="rule-b4463be2f52b0"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L784)

<a id="rule-5b80dab017016"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.scale_format == 'ue8m0')）`。缩放项 `inv_scale` 取 `fp8_e4m3_to_f32_and_rcp(scale_fp8_u32) * global_scale_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L757)

<a id="rule-a365deb0969e6"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(cluster_n == 1)；非（cutlass.const_expr(self.scale_format == 'ue8m0')）`。缩放项 `scale_float` 取 `global_scale_val * max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L751)

<a id="rule-da23d9a021d9b"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L861)

<a id="rule-ffa8f0fe93eee"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.output_both_sf_layouts)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L862)

<a id="rule-1008a4eeed953"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.output_both_sf_layouts)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L863)

<a id="rule-c1999063cd7b4"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；cutlass.const_expr(self.scale_format == 'ue8m0')`。缩放项 `scale_float` 取 `max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L841)

<a id="rule-b47759f9dd119"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L877)

<a id="rule-3eb86486c53bf"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L878)

<a id="rule-98fae92f5d8b7"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.output_both_sf_layouts)）；cutlass.const_expr(self.output_swizzled)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L879)

<a id="rule-0dcafb7de5014"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.scale_format == 'ue8m0')）`。缩放项 `inv_scale` 取 `fp8_e4m3_to_f32_and_rcp(scale_fp8_u32) * global_scale_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L852)

<a id="rule-612246cb25942"></a> `AddRMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(cluster_n == 1)）；非（cutlass.const_expr(self.scale_format == 'ue8m0')）`。缩放项 `scale_float` 取 `global_scale_val * max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L846)

<a id="rule-32257f340c0f5"></a> `AttentionConfig`。MMA 组织 `MMA_K_GRANULARITY` 取 `{16: 16, 8: 32}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/config.py#L82)

<a id="rule-e4c28e1e03357"></a> `AttentionConfig`。tile 配置 `SUPPORTED_MMA_TILE_MN` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/config.py#L81)

<a id="rule-e9b07c1c80056"></a> `AttentionMask.apply_mask`。几何形状 `acc_shape` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L194)

<a id="rule-183b539d71b2d"></a> `AttentionMask.apply_mask`。几何形状 `acc_shape` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L138)

<a id="rule-f8755f14889e8"></a> `AttentionMask.apply_mask`。几何形状 `acc_shape` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L146)

<a id="rule-8a696498f70da"></a> `AttentionMask.apply_mask`。分支 `n_block < 0`。块配置 `n_block` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L209)

<a id="rule-54ec323aac4b5"></a> `AttentionMask.apply_mask`。分支 `n_block < 0`。块配置 `n_block` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L153)

<a id="rule-64c7a4608c3da"></a> `AttentionMask.apply_mask`。分支 `n_block < 0`。块配置 `n_block` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L165)

<a id="rule-353b04e22acf6"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)`。MMA 组织 `mma_m_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L289)

<a id="rule-0b62fb59222a8"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)`。MMA 组织 `mma_m_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L232)

<a id="rule-7451d4d832e30"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)`。MMA 组织 `mma_m_idx` 取 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L248)

<a id="rule-b158779fb6e71"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。MMA 组织 `mma_m_idx` 取 `(m_block * self.tile_m + tScS_mn[tidx % threads_per_row, 0][0]) // self.qhead_per_kvhead_packgqa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L297)

<a id="rule-22d4fcaab7282"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。MMA 组织 `mma_m_idx` 取 `(m_block * self.tile_m + tScS_mn[tidx % threads_per_row, 0][0]) // self.qhead_per_kvhead_packgqa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L240)

<a id="rule-4c910e8b22923"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。MMA 组织 `mma_m_idx` 取 `(m_block * self.tile_m + tScS_mn[tidx % threads_per_row, 0][0]) // self.qhead_per_kvhead_packgqa`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L254)

<a id="rule-88c1a10618d6d"></a> `AttentionMask.apply_mask_sm100`。几何形状 `acc_shape` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L637)

<a id="rule-6f0ffae12a75e"></a> `AttentionMask.apply_mask_sm100`。几何形状 `acc_shape` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L389)

<a id="rule-94abcdaa298dd"></a> `AttentionMask.apply_mask_sm100`。分支 `n_block < 0`。块配置 `n_block` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L646)

<a id="rule-fae4460a7860d"></a> `AttentionMask.apply_mask_sm100`。分支 `n_block < 0`。块配置 `n_block` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L398)

<a id="rule-f5364c2f5f437"></a> `BatchDecodeCuteDSLWrapper.plan`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `head_dim ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L630)

<a id="rule-57f374e949b32"></a> `BatchDecodeCuteDSLWrapper.run`。缩放项 `scale_o` 取 `1.0 if o_scale is None else o_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L796)

<a id="rule-dfb8221d0c832"></a> `BatchDecodeCuteDSLWrapper.run`。缩放项 `scale_s` 取 `self._sm_scale if sm_scale is None else sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L777)

<a id="rule-9d956a97bafd0"></a> `BatchDecodeCuteDSLWrapper.run`。分支 `use_lse`。几何形状 `expected_lse_shape` 取 `(b, s_q, h_q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L784)

<a id="rule-f8af70b9d99e1"></a> `BatchDecodePagedCuteDSLWrapper.plan`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `head_dim ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1008)

<a id="rule-32e40b646643b"></a> `BatchDecodePagedCuteDSLWrapper.run`。缩放项 `o_scale_val` 取 `1.0 if o_scale is None else o_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1264)

<a id="rule-1f187d3dadfab"></a> `BatchDecodePagedCuteDSLWrapper.run`。缩放项 `scale_s` 取 `self._sm_scale if sm_scale is None else sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1221)

<a id="rule-4fc16b4b23488"></a> `BatchDecodePagedCuteDSLWrapper.run`。分支 `use_lse`。几何形状 `expected_lse_shape` 取 `(self._batch_size, q_len_per_req, self._num_qo_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1238)

<a id="rule-eaaf7b09fb35d"></a> `BatchMLADecodeCuteDSLWrapper.plan`。几何形状 `self._params_shape` 取 `tuple(self._params_torch.shape) if self._has_params else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L486)

<a id="rule-50cf54c035c51"></a> `BatchMLADecodeCuteDSLWrapper.run`。块配置 `block_split_kvs` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L656)

<a id="rule-d41c4f73a3be3"></a> `BatchPrefillCuteDSLWrapper.__init__`。数据类型 `self._in_dtype` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L195)

<a id="rule-4b4eb8f40f9f3"></a> `BatchPrefillCuteDSLWrapper.__init__`。数据类型 `self._out_dtype` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L196)

<a id="rule-09667c4643a7c"></a> `BatchPrefillCuteDSLWrapper.plan`。tile 配置 `mma_tiler_n` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L304)

<a id="rule-a7bfdba428098"></a> `BatchPrefillCuteDSLWrapper.plan`。几何形状 `params_shape` 取 `tuple(self._params_torch.shape) if self._has_params else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L332)

<a id="rule-b907b2b190d12"></a> `BatchPrefillCuteDSLWrapper.plan`。数据类型 `_torch_out_dtype_map` 取 `{torch.float16: torch.float16, torch.bfloat16: torch.bfloat16, torch.float8_e4m3fn: torch.float16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L352)

<a id="rule-54f14a8ea2a13"></a> `BatchPrefillCuteDSLWrapper.plan`。缩放项 `self._scale_output` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L327)

<a id="rule-2ff42dd294cc2"></a> `BatchPrefillCuteDSLWrapper.plan`。缩放项 `self._scale_softmax_log2` 取 `self._sm_scale * log2_e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L326)

<a id="rule-63708d6754a15"></a> `BitOrder.initial`。线程布局 `thread_stop` 取 `thread_start + log_threads_per_transform`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L109)

<a id="rule-8a251fe14ea96"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。步幅 `stride_b_kv` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L112)

<a id="rule-2e42e6807b5dd"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。步幅 `stride_b_o` 取 `d * h_r * h_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L113)

<a id="rule-cc9b49deb4ede"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。步幅 `stride_b_q` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L111)

<a id="rule-c53f8ca71c029"></a> `BlackwellFusedMultiHeadAttentionForward._create_mma_fragments`。缩放项 `p_scale` 取 `self.config.qk_acc_dtype.width // self.q_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L332)

<a id="rule-872f85480d899"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L714)

<a id="rule-9fc332e77f00a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(2, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L211)

<a id="rule-1ff507237d1a7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。tile 配置 `mma_qk_tiler_k` 取 `self.rope_dim if self.seq_len_q == 1 else self.rope_dim * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L218)

<a id="rule-efae9badf866e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。tile 配置 `self.mma_pv_tiler` 取 `(self.mma_pv_tiler_mn[0], self.mma_pv_tiler_mn[1], self.mma_qk_tiler[1] * self.mma_qk_tiler[2] // self.mma_pv_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L229)

<a id="rule-1fb31590bdfb1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。tile 配置 `self.mma_qk_rope_tiler` 取 `(self.mma_qk_tiler_mn[0], self.mma_qk_tiler_mn[1], self.rope_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L224)

<a id="rule-4bed4d14b2b6f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。tile 配置 `self.mma_qk_tiler` 取 `(self.mma_qk_tiler_mn[0], self.mma_qk_tiler_mn[1], mma_qk_tiler_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L219)

<a id="rule-3dc2954c7f0f1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 数 `self.num_compute_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L216)

<a id="rule-6a886d76934f3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 数 `self.warps_in_n` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L215)

<a id="rule-ee9a9cea844c3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 配置 `self.compute_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L241)

<a id="rule-613e7d3c8733e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 配置 `self.correction_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L242)

<a id="rule-2ccd17b881001"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 配置 `self.empty_warp_ids` 取 `(11,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L247)

<a id="rule-863f05ab66656"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 配置 `self.load_pt_warp_id` 取 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L246)

<a id="rule-b9542f4e10ef2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 配置 `self.load_tma_warp_id` 取 `9`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L245)

<a id="rule-a2070e9abb1f1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L243)

<a id="rule-547e62aa89dca"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L217)

<a id="rule-d4c507fc03a8e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。MMA 组织 `self.mma_o_stage` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L293)

<a id="rule-55989a932f4b3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。MMA 组织 `self.mma_s_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L290)

<a id="rule-9a7b8d14e6c97"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。MMA 组织 `self.p_mma_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L291)

<a id="rule-13bef3857a0e9"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`。tile 配置 `cta_pv_tiler` 取 `(self.mma_pv_tiler[0] // self.cluster_shape_mnk[0], self.mma_pv_tiler[1], self.mma_pv_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2945)

<a id="rule-cd20c2322fece"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.compute`。tile 配置 `first_mask_tile_idx` 取 `k_tile_total - mask_tile_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2381)

<a id="rule-21599b4967cad"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.compute`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2406)

<a id="rule-63936077aa6ee"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.compute`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2432)

<a id="rule-7c4f51bccee2e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.compute`。计数 `mask_tile_count` 取 `(self.seq_len_q - 2 + tile_n - 1) // tile_n + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2376)

<a id="rule-c600b1ee7fc5b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.correction`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2523)

<a id="rule-956bf3d941617"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`。tile 配置 `cta_pv_tiler` 取 `(self.mma_pv_tiler[0] // self.cluster_shape_mnk[0], self.mma_pv_tiler[1], self.mma_pv_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3205)

<a id="rule-ca522f3faf899"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`。tile 配置 `page_per_tile` 取 `self.mma_qk_tiler[1] // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1585)

<a id="rule-b3a06714bd296"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_tile`。tile 配置 `page_per_tile` 取 `self.mma_pv_tiler[2] * self.iterations_pv_k // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1970)

<a id="rule-30293aaa9da30"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_o_pipeline`。线程布局 `consumer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids) * self.cluster_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3455)

<a id="rule-aabd38d9da67c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_s_pipeline`。线程布局 `consumer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids) * self.cluster_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3356)

<a id="rule-41a5a7ee8b510"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_cor_pipeline`。线程布局 `producer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3421)

<a id="rule-8d34893ea89d2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_mma_pipeline`。线程布局 `producer_thread_size` 取 `self.threads_per_warp * len(self.compute_warp_ids) * self.cluster_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3388)

<a id="rule-e9ffb6164da37"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`。尺寸 `page_tile_size` 取 `min(self.page_size, cta_mn) if is_k_load else min(self.page_size, mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L790)

<a id="rule-3d2fcb51ea6cb"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`。tile 配置 `cta_qk_tiler` 取 `(self.mma_qk_tiler[0] // self.cluster_shape_mnk[0], self.mma_qk_tiler[1], self.mma_qk_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2662)

<a id="rule-9e46a2d514635"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L931)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
