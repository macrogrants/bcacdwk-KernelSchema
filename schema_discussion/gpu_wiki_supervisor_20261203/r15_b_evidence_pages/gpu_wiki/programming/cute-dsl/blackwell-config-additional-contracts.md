# BLACKWELL · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-13c971d048db6b7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。配置 `self.threads_per_cta` 在本体取 `self.threads_per_warp * len((self.mma_warp_id, *self.ldgsts_a_warp_id, self.tma_b_warp_id, *self.epilog_warp_id, self.sched_warp_id, self.sync_transform_warp_id))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L474)

<a id="contract-b03ba5e7cbccb3f"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。配置 `self.iter_acc_early_release_in_epilogue` 在本体取 `self.num_sf_tmem_cols // self.epi_tile_n_required`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L722)

<a id="contract-2b653e419a8d0eb"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。配置 `self.iter_acc_early_release_in_epilogue` 在本体取 `self.num_sf_tmem_cols // self.epi_tile_n`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L616)

[返回BLACKWELL 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
