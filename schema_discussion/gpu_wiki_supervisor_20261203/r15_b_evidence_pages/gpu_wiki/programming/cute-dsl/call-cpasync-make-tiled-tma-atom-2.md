# cpasync.make_tiled_tma_atom · 调用时的参数与作用域（2）

按 global、shared、tile 和多播条件构造描述符与 TMA atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1eb48a90a2a706"></a> `FlashAttentionBackwardSm90.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`mQ`，`cute.select(self.sQ_layout, mode=[0, 1])`，`(self.tile_m, self.tile_hdim)`。 [flash_bwd_sm90.py 第 462 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L462)

<a id="args-99acfc81942f53"></a> `FlashAttentionBackwardSm90.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`mV`，`cute.select(self.sV_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdimv)`。 [flash_bwd_sm90.py 第 474 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L474)

<a id="args-9a09bd2eaa6146"></a> `FlashAttentionBackwardSm90.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`mdO`，`cute.select(self.sdO_layout, mode=[0, 1])`，`(self.tile_m, self.tile_hdimv)`。 [flash_bwd_sm90.py 第 480 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L480)

<a id="args-4c05b87001aec3"></a> `FlashAttentionBackwardSm90.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`mdK_tma`，`cute.select(self.sK_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdim)`。 [flash_bwd_sm90.py 第 497 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L497)

<a id="args-a0ccce020c649b"></a> `FlashAttentionBackwardSm90.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`mdV_tma`，`cute.select(self.sV_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdimv)`。 [flash_bwd_sm90.py 第 503 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L503)

<a id="args-3daefe7bfc8f0f"></a> `FlashAttentionForwardSm100.__call__`：`tma_store_op`，`mO`，`cute.select(sO_layout, mode=[0, 1])`，`self.epi_tile`。 [flash_fwd_sm100.py 第 652 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L652)

<a id="args-432b40525d9bf0"></a> `FlashAttentionForwardSm90.__call__`：`gmem_tiled_copy_KV`，`mK`，`cute.select(self.sK_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdim)`，`1`。 [flash_fwd_sm90.py 第 288 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L288)

<a id="args-35a55e385bfa31"></a> `FlashAttentionForwardSm90.__call__`：`gmem_tiled_copy_KV`，`mV`，`cute.select(self.sV_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdimv)`，`1`。 [flash_fwd_sm90.py 第 295 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L295)

<a id="args-f7b21a535c3e20"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`tma_store_op`，`mdS`，`cute.select(sdS_layout_staged, mode=[0, 1])`，`self.tile_dS`。 [flash_bwd_mla_sm100.py 第 547 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L547)

<a id="args-d93bdfe85bdce9"></a> `GatedDeltaNetChunkedKernel.__call__`：`tma_store_op`，`o`，`o_smem_layout`，`self.mma_tiler_qkv[:2]`。 [gated_delta_net_chunked.py 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L771)

<a id="args-2a1ba16c1649c6"></a> `GemmSm100.__call__`：`a_op`，`mA`，`tma_smem_layout`，`tma_smem_layout.shape`，`internal_type=cutlass.TFloat32 if mA.element_type is Float32 else None`。 [gemm_sm100.py 第 634 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L634)

<a id="args-4f550ba53149af"></a> `GemmTmaBase._make_tma_atoms_and_tensors`：`op`，`tensor`，`smem_layout`，`smem_tile`，`num_multicast=mcast_dim`。 [gemm_base.py 第 732 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L732)

<a id="args-224ad4bb8bc758"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`：`op`，`tensor_d`，`epi_smem_layout`，`d_cta_v_layout`。 [gemm_base.py 第 714 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L714)

<a id="args-e9482bb2888cac"></a> `NVFP4QuantizeTMAKernel.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`gInput`，`smem_single_composed`，`cta_tiler`。 [nvfp4_quantize.py 第 1004 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1004)

<a id="args-46a74a13cdc7ce"></a> `PersistentDenseGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`c`，`epi_smem_layout`，`self.epi_tile`。 [dense_gemm_persistent.py 第 503 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L503)

<a id="args-ecd06f22f26735"></a> `RMSNormBackward.__call__`：`tma_op`，`mX`，`tma_smem_layout`，`tiler_mn`。 [rmsnorm.py 第 658 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L658)

<a id="args-f9c2a3d6df17a2"></a> `RMSNormBackward.__call__`：`tma_op`，`mdO`，`tma_smem_layout`，`tiler_mn`。 [rmsnorm.py 第 659 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L659)

<a id="args-ed54d74950c86a"></a> `SSDKernel.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`cumsum_delta`，`cumsum_delta_linear_smem_layout`，`cumsum_delta_cta_v_layout`。 [ssd_kernel.py 第 499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L499)

<a id="args-1a6504d793d0f2"></a> `SSDKernel.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`d`，`d_linear_smem_layout`，`d_cta_v_layout`。 [ssd_kernel.py 第 515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L515)

<a id="args-13cbf6fcecabac"></a> `SSDKernel.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`delta`，`delta_linear_smem_layout`，`delta_cta_v_layout`。 [ssd_kernel.py 第 482 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L482)

<a id="args-3d29c39fe9f9ea"></a> `SSDKernel.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`init_states`，`p_smem_layout_istate`，`init_states_cta_v_layout`。 [ssd_kernel.py 第 531 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L531)

<a id="args-577233b75eb794"></a> `SSDKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`fstate`，`p_smem_layout_store`，`p_cta_v_layout`。 [ssd_kernel.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L556)

<a id="args-396ca356e65a3a"></a> `SSDKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`y`，`y_smem_layout`，`y_cta_v_layout`。 [ssd_kernel.py 第 544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L544)

<a id="args-b6813f47252d99"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`c_tensor`，`epi_smem_layout`，`self.epi_tile`。 [dense_blockscaled_gemm_sm100.py 第 491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L491)

<a id="args-52129c590e4395"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`c_tensor`，`epi_smem_layout`，`self.epi_tile`。 [dense_blockscaled_gemm_sm103.py 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L464)

<a id="args-d81cc769c336d8"></a> `_FullyFusedDeltaRuleSm120.__call__`：`tma_load_op`，`g_k`，`k_smem_layout`，`(self.D, self.BLK_KV)`。 [delta_rule_sm120.py 第 1525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1525)

<a id="args-f19f03c2f24f3e"></a> `_FullyFusedDeltaRuleSm120.__call__`：`tma_load_op`，`g_q`，`q_smem_layout`，`(self.BLK_Q, self.D)`。 [delta_rule_sm120.py 第 1522 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1522)

<a id="args-518a4ffb33f71d"></a> `_FullyFusedDeltaRuleSm120.__call__`：`tma_load_op`，`g_v`，`v_smem_layout`，`(self.D, self.BLK_KV)`。 [delta_rule_sm120.py 第 1528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1528)

<a id="args-6710e0485bfc4b"></a> `_FullyFusedDeltaRuleSm120.__call__`：`tma_store_op`，`g_o`，`o_smem_layout`，`(self.D, self.BLK_Q)`。 [delta_rule_sm120.py 第 1533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1533)

<a id="args-1aa4a10187df8a"></a> `_FullyFusedDeltaRuleSm90.__call__`：`tma_load_op`，`g_k`，`k_smem_layout`，`(self.D, self.BLK_KV)`。 [delta_rule_sm90.py 第 1806 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1806)

<a id="args-648e6f206c01cd"></a> `_FullyFusedDeltaRuleSm90.__call__`：`tma_load_op`，`g_q`，`q_smem_layout`，`(self.BLK_Q, self.D)`。 [delta_rule_sm90.py 第 1803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1803)

<a id="args-29dc2e6f27f6b7"></a> `_FullyFusedDeltaRuleSm90.__call__`：`tma_load_op`，`g_v`，`v_smem_layout`，`(self.D, self.BLK_KV)`。 [delta_rule_sm90.py 第 1809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1809)

<a id="args-7613714edf7cc1"></a> `_FullyFusedDeltaRuleSm90.__call__`：`tma_store_op`，`g_o`，`o_smem_layout`，`(self.D, self.BLK_Q)`。 [delta_rule_sm90.py 第 1814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1814)

<a id="args-d73ab41fb71fb1"></a> `dQdQvGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`mdQ`，`dQ_epi_smem_layout`，`self.epi_tile_dQ`。 [flash_bwd_mla_dq_dqv_sm100.py 第 326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L326)

<a id="args-9e1f3187b3b80a"></a> `dQdQvGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`mdQv`，`dQv_epi_smem_layout`，`self.epi_tile_dQv`。 [flash_bwd_mla_dq_dqv_sm100.py 第 320 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L320)

<a id="args-a5bef948db880d"></a> `go`：`cpasync.CopyBulkTensorTileG2SOp()`，`g_src`，`cute.make_layout(TILE)`，`(TILE,)`。 [racecheck_repro_1d_tensor.py 第 69 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L69)

<a id="args-416a3b3efdea8f"></a> `host_function`：`cpasync.CopyBulkTensorTileS2GOp()`，`c`，`epi_smem_layout`，`epi_tile`。 [dense_gemm_5.py 第 589 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L589)

<a id="args-1973ef5da632c2"></a> `make_packgqa_tiled_tma_atom`：`op`，`gmem_tensor`，`smem_layout`，`((qhead_per_kvhead, cta_tiler[0] // qhead_per_kvhead), cta_tiler[1])`。 [pack_gqa.py 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L63)

[返回cpasync.make_tiled_tma_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
