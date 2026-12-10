# cute.make_tiled_copy_C · 调用时的参数与作用域

按 C 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-44577049e2e000"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [delta_rule_cp_sm90.py 第 1898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1898)

<a id="args-68261b6b27ecbd"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：copy atom为 `store_atom`，目标分片/映射为 `tiled_mma`。 [delta_rule_cp_sm90.py 第 1899 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1899)

<a id="args-689cb26770a48f"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_gmem`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [delta_rule_cp_sm90.py 第 670 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L670)

<a id="args-7e30867d44cf7d"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_smem`：copy atom为 `stsm_atom`，目标分片/映射为 `tiled_mma`。 [delta_rule_cp_sm90.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L651)

<a id="args-b0ccbeb8c440ad"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`：copy atom为 `stsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_cp_sm90.py 第 2513 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2513)

<a id="args-754a179b2acab0"></a> `CPDeltaRuleTPrecomputeSm90.store_ikk_to_smem`：copy atom为 `stsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_cp_sm90.py 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L130)

<a id="args-25aa27c3f6c25b"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：copy atom为 `ldsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_cp_sm90.py 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L172)

<a id="args-e1b00ec060b3ca"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：copy atom为 `store_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_cp_sm90.py 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L182)

<a id="args-441bbd7eb45bcd"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：copy atom为 `o_atom`，目标分片/映射为 `tiled_mma`。 [collective_inverse_hmma.py 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L217)

<a id="args-8b2acdb0fbb776"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：copy atom为 `O_atom_r2s`，目标分片/映射为 `tiled_mma2`。 [collective_inverse_hmma.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L319)

<a id="args-39872623cb1766"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：copy atom为 `O_atom_s2r`，目标分片/映射为 `tiled_mma2`。 [collective_inverse_hmma.py 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L318)

<a id="args-c42a0cda615d1d"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：copy atom为 `o_atom`，目标分片/映射为 `tiled_mma`。 [collective_inverse_hmma.py 第 136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L136)

<a id="args-e8419af8a5752b"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：copy atom为 `gmem_copy_atom_DKV`，目标分片/映射为 `tiled_mma_dkv`。 [_dkdv_generic_sm80.py 第 415 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L415)

<a id="args-be73bf901a2a33"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：copy atom为 `gmem_copy_atom_DQ`，目标分片/映射为 `tiled_mma_dq`。 [_dq_generic_sm80.py 第 367 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L367)

<a id="args-60a1e5c8af6bd5"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：copy atom为 `smem_copy_atom_O`，目标分片/映射为 `tiled_mma`。 [_fwd_generic_sm80.py 第 925 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L925)

<a id="args-0cac17bd8179f9"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：copy atom为 `smem_copy_atom_O`，目标分片/映射为 `tiled_mma_pv`。 [_fwd_d512_sm90.py 第 1768 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1768)

<a id="args-14abb358bd35c0"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：copy atom为 `smem_copy_atom_P`，目标分片/映射为 `tiled_mma_qk`。 [_fwd_d512_sm90.py 第 1056 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1056)

<a id="args-0513c815cf1ec1"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：copy atom为 `smem_copy_atom_O`，目标分片/映射为 `tiled_mma`。 [_fwd_generic_sm80.py 第 1796 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1796)

<a id="args-9527926c26b777"></a> `FlashAttentionBackwardPostprocess.kernel`：copy atom为 `copy_atom_r2s_dQ`，目标分片/映射为 `tiled_mma`。 [flash_bwd_postprocess.py 第 540 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L540)

<a id="args-dbbd43d21ac264"></a> `FlashAttentionBackwardSm80.epilogue`：copy atom为 `smem_copy_atom_dKV`，目标分片/映射为 `tiled_mma`。 [flash_bwd.py 第 1087 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1087)

<a id="args-4674c18c63035a"></a> `FlashAttentionBackwardSm80.kernel`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), self.dtype, num_bits_per_copy=2 * self.dtype.width)`，目标分片/映射为 `tiled_mma_sdp`。 [flash_bwd.py 第 693 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L693)

<a id="args-9ca333f5236c42"></a> `FlashAttentionForwardBase.epilogue`：copy atom为 `smem_copy_atom_O`，目标分片/映射为 `tiled_mma`。 [flash_fwd.py 第 355 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L355)

<a id="args-fe13412f31b836"></a> `FlashAttentionForwardSm90.mma`：copy atom为 `smem_copy_atom_P`，目标分片/映射为 `tiled_mma_qk`。 [flash_fwd_sm90.py 第 990 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L990)

<a id="args-43e213705b9904"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=4, transpose=False), mat_32x32.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2784)

<a id="args-770bf55f9898d8"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=4, transpose=False), mat_64x64.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2875)

<a id="args-9febf5789a0e2f"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.StMatrix8x8x16bOp(num_matrices=1, transpose=False), mat_16x16.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2675 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2675)

<a id="args-3bb51ee953700d"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_mma`。 [kda_fully_fused_sm100_wip.py 第 5170 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5170)

<a id="args-e3e7ea3c8f2a76"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_mma2`。 [kda_fully_fused_sm100_wip.py 第 5308 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5308)

<a id="args-f85241e5b01b25"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma2`。 [kda_fully_fused_sm100_wip.py 第 5307 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5307)

<a id="args-69ee9143886384"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_mma`。 [kda_fully_fused_sm100_wip.py 第 5035 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5035)

<a id="args-6c1244dc348b43"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_epi_r2s, self.inverse_dtype)`，目标分片/映射为 `tiled_mma_epi_fake`。 [kda_fully_fused_sm100_wip.py 第 3418 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3418)

<a id="args-28289a56df3561"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_epi_r2s, self.io_dtype)`，目标分片/映射为 `tiled_mma_epi_fake`。 [kda_fully_fused_sm100_wip.py 第 3415 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3415)

<a id="args-57ea33134a749d"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_epi_s2r, self.inverse_dtype)`，目标分片/映射为 `tiled_mma_epi_fake`。 [kda_fully_fused_sm100_wip.py 第 3412 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3412)

<a id="args-46509554cba440"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_epi_s2r, self.io_dtype)`，目标分片/映射为 `tiled_mma_epi_fake`。 [kda_fully_fused_sm100_wip.py 第 3411 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3411)

<a id="args-c83f8ff77152b9"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_r2s, self.inverse_dtype)`，目标分片/映射为 `tiled_mma_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3381 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3381)

<a id="args-724e656ccfc7a0"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_r2s, self.q_dtype)`，目标分片/映射为 `tiled_mma_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3380 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3380)

<a id="args-7f964cb1c2a981"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_mma`。 [inv.py 第 376 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L376)

<a id="args-faf75ce6ec132b"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_mma2`。 [inv.py 第 499 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L499)

<a id="args-1ea2be373c74cc"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma2`。 [inv.py 第 498 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L498)

<a id="args-df1a41e3eccf22"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_mma`。 [inv.py 第 240 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L240)

<a id="args-b0e2a9c45367f1"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：copy atom为 `ldsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_sm120.py 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L244)

<a id="args-80e028611b3c8e"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：copy atom为 `stsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_sm120.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L226)

<a id="args-05cf9240fe4c14"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_t4`，目标分片/映射为 `sk_tiled_mma`。 [delta_rule_sm120.py 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L825)

<a id="args-ad2a3befb0cb13"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `o_stsm`，目标分片/映射为 `o1_tiled_mma`。 [delta_rule_sm120.py 第 873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L873)

<a id="args-f2890219e5239a"></a> `_FullyFusedDeltaRuleSm120.qk_store`：copy atom为 `stsm_atom`，目标分片/映射为 `qk_tiled_mma`。 [delta_rule_sm120.py 第 351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L351)

<a id="args-9f863a19dc16df"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：copy atom为 `ldsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_sm90.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L258)

<a id="args-a712fa63af1b64"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：copy atom为 `stsm_atom`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_sm90.py 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L240)

<a id="args-9551a32a2762aa"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：copy atom为 `ldsm_t4`，目标分片/映射为 `sk_tiled_mma`。 [delta_rule_sm90.py 第 790 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L790)

<a id="args-c145650536ab1f"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：copy atom为 `o_stsm`，目标分片/映射为 `o1_tiled_mma`。 [delta_rule_sm90.py 第 813 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L813)

<a id="args-2e175be23e6f8b"></a> `_FullyFusedDeltaRuleSm90.kv_load`：copy atom为 `copy_atom_kv`，目标分片/映射为 `kv_tiled_mma`。 [delta_rule_sm90.py 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L621)

<a id="args-12d49f5b80596c"></a> `_FullyFusedDeltaRuleSm90.kv_store`：copy atom为 `copy_atom_kv`，目标分片/映射为 `kv_tiled_mma`。 [delta_rule_sm90.py 第 637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L637)

<a id="args-47439177b0d3a2"></a> `_FullyFusedDeltaRuleSm90.qk_store`：copy atom为 `stsm_atom`，目标分片/映射为 `qk_tiled_mma`。 [delta_rule_sm90.py 第 340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L340)

<a id="args-115ab4a1e76eb7"></a> `get_smem_load_C`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [copy_utils.py 第 568 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L568)

<a id="args-8c459cd66c66c0"></a> `get_smem_load_C`：copy atom为 `copy_atom_RS`，目标分片/映射为 `tiled_mma`。 [copy_utils.py 第 575 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L575)

<a id="args-bc2ad1c9a8f195"></a> `get_smem_store_C`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [copy_utils.py 第 543 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L543)

<a id="args-ac67389f3179fe"></a> `load_tensor_as_c`：copy atom为 `ldsm_atom`，目标分片/映射为 `tiled_mma`。 [helpers.py 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L164)

[返回cute.make_tiled_copy_C 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
