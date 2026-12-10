# cute.arch.cp_async_bulk_wait_group · 调用时的参数与作用域

按给定未完成组上限等待 bulk 搬运。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6f35b2bf36c0bc"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`0`，`read=True`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3058 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3058)

<a id="args-89bbccaf0deafa"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`0`，`read=True`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2272)

<a id="args-b820ede88b572c"></a> `ChunkDeltaRuleFwdH.kernel`：`0`，`read=True`。 [chunk_delta_h_sm100.py 第 1561 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1561)

<a id="args-db8b923a5ea688"></a> `ChunkGlaFwdO.kernel`：`0`，`read=True`。 [fwd_o_sm100.py 第 1057 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1057)

<a id="args-d2e87a41a96b29"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`0`，`read=True`。 [chunk_wy_dqkg_sm100.py 第 2787 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2787)

<a id="args-6a912b826de4ec"></a> `CollectiveStoreTma.step`：`0`。 [collective_store_tma.py 第 191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L191)

<a id="args-4964164f28ec67"></a> `EpilogueRole.run`：`0`，`read=True`。 [epilogue.py 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L164)

<a id="args-ce437b08a6faa1"></a> `EpilogueRole.run`：`1`，`read=True`。 [epilogue.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L162)

<a id="args-9416ed52ed32f0"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`：`0`，`read=True`。 [_dkdv_d512_sm90.py 第 1711 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1711)

<a id="args-d3b15267b9b714"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`：`0`，`read=True`。 [_dkdv_d512_sm90.py 第 1636 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1636)

<a id="args-35ca6185aba649"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`：`0`。 [_dkdv_d512_sm90.py 第 1145 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1145)

<a id="args-ced78b64fdb57d"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`：`0`。 [_dkdv_d512_sm90.py 第 1427 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1427)

<a id="args-2a5e789f0a4284"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`：`0`，`read=True`。 [_dkdv_d384_sm90.py 第 2231 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2231)

<a id="args-9b25d716a9ba13"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`：`0`，`read=True`。 [_dkdv_d384_sm90.py 第 2355 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2355)

<a id="args-109e9a606bac4d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`：`0`，`read=True`。 [_dkdv_d384_sm90.py 第 2165 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2165)

<a id="args-cb603a4706c83a"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`：`0`，`read=True`。 [_dkdv_d384_sm90.py 第 2289 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2289)

<a id="args-bca680c0acfdd5"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`：`0`。 [_dkdv_d384_sm90.py 第 1563 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1563)

<a id="args-bb6c82a0bd90bd"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`：`0`。 [_dkdv_d384_sm90.py 第 1927 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1927)

<a id="args-c31108a1bca9b0"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`：`0`，`read=True`。 [_dq_d512_sm90.py 第 1826 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1826)

<a id="args-98ebfd6e765e07"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`0`。 [_dq_d512_sm90.py 第 1516 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1516)

<a id="args-ca5cfac4875a5c"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：`0`，`read=True`。 [_dq_d384_sm90.py 第 2050 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2050)

<a id="args-50685deecdfbfd"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`0`。 [_dq_d384_sm90.py 第 1731 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1731)

<a id="args-ea734ea27ce742"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`0`，`read=True`。 [_fwd_d512_sm90.py 第 1837 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1837)

<a id="args-aaec68e6777174"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`0`，`read=True`。 [flash_bwd_sm100.py 第 3713 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3713)

<a id="args-6b9d01d2ee65ff"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`0`，`read=read_flag`。 [flash_bwd_sm100.py 第 3651 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3651)

<a id="args-12d94bae56919a"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`self.sdQaccum_stage - 1`，`read=read_flag`。 [flash_bwd_sm100.py 第 3648 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3648)

<a id="args-ffd6c77eab918d"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`0`，`read=read_flag`。 [flash_bwd_sm100.py 第 4017 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4017)

<a id="args-0a9a19225ee530"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`0`，`read=True`。 [flash_bwd_sm90.py 第 1926 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1926)

<a id="args-34488aa4f1d1d4"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`0`，`read=read_flag`。 [flash_bwd_sm90.py 第 1883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1883)

<a id="args-0a42fa958b8d6a"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`num_dQ_chunks - 1 - warp_group_idx`，`read=read_flag`。 [flash_bwd_sm90.py 第 1842 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1842)

<a id="args-fc5e89dae70f55"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`0`，`read=True`。 [flash_bwd_sm90.py 第 1705 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1705)

<a id="args-4adaca25037ede"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`0`，`read=read_flag`。 [flash_bwd_sm90.py 第 1732 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1732)

<a id="args-b7cfa72a79a6b1"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`1`，`read=True`。 [flash_bwd_sm90.py 第 1679 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1679)

<a id="args-e4e049fa1755d9"></a> `FlashAttentionBackwardSm90.mma`：`0`，`read=True`。 [flash_bwd_sm90.py 第 1443 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1443)

<a id="args-e347baab9a9095"></a> `FlashAttentionForwardBase.epilogue`：`0`，`read=True`。 [flash_fwd.py 第 417 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L417)

<a id="args-838ba9615f51b7"></a> `FlashAttentionForwardSm100.epilogue_s2g`：`self.q_stage - 1 - stage`，`read=True`。 [flash_fwd_sm100.py 第 3098 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3098)

<a id="args-492d1418694937"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`1 - split`，`read=True`。 [flash_fwd_mla_sm100.py 第 3122 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3122)

<a id="args-dc62ef6177b7ac"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`self.num_stages_P - 1`，`read=True`。 [flash_fwd_mla_sm100.py 第 2847 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2847)

<a id="args-5d6b91e134c986"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`1 - self.num_stages_dSt`，`read=True`。 [flash_bwd_mla_sm100.py 第 1920 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1920)

<a id="args-164d4ed6c676cf"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：`0`。 [gated_delta_net_chunked.py 第 3642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3642)

<a id="args-9373accdc10d7b"></a> `KDAChunkwise.kernel`：`0`，`read=True`。 [kda_fully_fused_sm100_wip.py 第 4130 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4130)

<a id="args-6fb7e4b86a8ae1"></a> `LinearAttentionChunkwise.kernel`：`0`，`read=True`。 [linear_attn_sm100.py 第 1426 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1426)

<a id="args-515d17d4cbfba0"></a> `LinearAttentionChunkwiseDecay.kernel`：`0`，`read=True`。 [lightning_attn_sm100.py 第 2071 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2071)

<a id="args-42adcc4fcbde7a"></a> `PersistentDenseGemmKernel.kernel`：`0`，`read=False`。 [gemm_allreduce_two_shot.py 第 1341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1341)

<a id="args-4933320a5d954c"></a> `PipelineTmaStore.producer_acquire`：`self.num_stages - 1`，`read=self._read`，`loc=loc`，`ip=ip`。 [pipeline.py 第 321 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L321)

<a id="args-f550e32e7c9806"></a> `PipelineTmaStore.producer_tail`：`0`，`read=self._read`，`loc=loc`，`ip=ip`。 [pipeline.py 第 325 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L325)

<a id="args-2425482c2f6da5"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`0`，`read=True`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2114)

<a id="args-f2c8b838d9e711"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`0`，`read=False`。 [grouped_gemm_masked_blackwell.py 第 2132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2132)

<a id="args-67634961ccf654"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.num_c_stage - 1`，`read=False`。 [grouped_gemm_masked_blackwell.py 第 2061 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2061)

<a id="args-5fd691e1770c9c"></a> `TensorMapManagerSm90.update_tensormap`：`0`，`read=True`。 [tensormap_manager.py 第 50 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tensormap_manager.py#L50)

<a id="args-bd9fe242e72fc3"></a> `TensorMapManagerSm90.update_tensormap_shape`：`0`，`read=True`。 [tensormap_manager.py 第 90 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tensormap_manager.py#L90)

<a id="args-b09dec0a1c51b8"></a> `_store_one_dQaccum_sm90`：`num_dQ_warp_groups - 1 - warp_group_idx`，`read=True`。 [block_sparse_utils.py 第 1466 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1466)

<a id="args-e41118a60771d4"></a> `_store_one_dQaccum_sm90`：`num_mma_warp_groups - 1 - warp_group_idx`，`read=True`。 [block_sparse_utils.py 第 1357 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1357)

[返回cute.arch.cp_async_bulk_wait_group 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
