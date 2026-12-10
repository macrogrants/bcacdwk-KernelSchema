# cute.make_tiled_mma · 调用时的参数与作用域

用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-964863313b74ef"></a> `BlackwellDenseGemmBf16Fp4Kernel._setup_attributes`：atom为 `op`，线程布局为 `tC`，排列为 `permutation_mnk=permutation_mnk`。 [dense_gemm_bf16_fp4_blackwell.py 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L264)

<a id="args-22114cdd5489dc"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：atom为 `WarpMmaTF32Op((16, 8, 8))`。 [delta_rule_cp_sm90.py 第 1893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1893)

<a id="args-105a8039d9427f"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：atom为 `warp.MmaF16BF16Op(cutlass.Float16, cutlass.Float32, (16, 8, 16))`，线程布局为 `(1, 1, 1)`，排列为 `permutation_mnk=(16, 16, 16)`。 [collective_inverse_hmma.py 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L181)

<a id="args-d3fa34e8d2cf3c"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：atom为 `warp.MmaF16BF16Op(cutlass.Float16, cutlass.Float32, (16, 8, 16))`，线程布局为 `(1, 1, 1)`，排列为 `permutation_mnk=(16, 16, 32)`。 [collective_inverse_hmma.py 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L264)

<a id="args-c49522ae62730b"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：atom为 `warp.MmaF16BF16Op(cutlass.Float16, cutlass.Float32, (16, 8, 16))`，线程布局为 `(1, 1, 1)`，排列为 `permutation_mnk=(16, 32, 16)`。 [collective_inverse_hmma.py 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L270)

<a id="args-1c59ba33a4648a"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：atom为 `warp.MmaF16BF16Op(cutlass.Float16, cutlass.Float32, (16, 8, 8))`，线程布局为 `(1, 1, 1)`，排列为 `permutation_mnk=(16, 8, 8)`。 [collective_inverse_hmma.py 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L83)

<a id="args-4b82ac33443326"></a> `DenseGemmKernel._setup_attributes`：atom为 `mma_op`，线程布局为 `atom_layout`，排列为 `permutation_mnk=permutation_mnk`。 [dense_blockscaled_gemm_sm120_b12x.py 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L299)

<a id="args-fc84be29d66b84"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, Float32, (16, 8, 16))`，线程布局为 `atom_layout`，排列为 `permutation_mnk=permutation_mnk`。 [_dkdv_generic_sm80.py 第 215 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L215)

<a id="args-5c34fa9f8d00e9"></a> `FFPAAttnBwdDQSm80SplitDGeneric._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, Float32, (16, 8, 16))`，线程布局为 `atom_layout`，排列为 `permutation_mnk=permutation_mnk`。 [_dq_generic_sm80.py 第 196 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L196)

<a id="args-13fba94655f6ae"></a> `FFPAAttnFwdSm80SplitD._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, Float32, (16, 8, 16))`，线程布局为 `(self.num_threads // 32, 1, 1)`，排列为 `permutation_mnk=(self.num_threads // 32 * 16, 16, 16)`。 [_fwd_generic_sm80.py 第 268 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L268)

<a id="args-250dcc42d2273d"></a> `FFPAAttnSm80SplitDPersistQ._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, Float32, (16, 8, 16))`，线程布局为 `(self.num_threads // 32, 1, 1)`，排列为 `permutation_mnk=(self.num_threads // 32 * 16, 16, 16)`。 [_fwd_generic_sm80.py 第 1159 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1159)

<a id="args-f5743c7fad1554"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, Float32, (16, 8, 16))`，线程布局为 `atom_layout_dQ`，排列为 `permutation_mnk=(atom_layout_dQ[0] * 16, atom_layout_dQ[1] * 16, 16)`。 [flash_bwd_postprocess.py 第 99 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L99)

<a id="args-61d113d47d0f18"></a> `FlashAttentionBackwardSm80._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, cutlass.Float32, (16, 8, 16))`，线程布局为 `AtomLayoutSdP`，排列为 `permutation_mnk=(AtomLayoutSdP[0] * 16, AtomLayoutSdP[1] * 16, 16)`。 [flash_bwd.py 第 310 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L310)

<a id="args-fb9959ddfee673"></a> `FlashAttentionBackwardSm80._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, cutlass.Float32, (16, 8, 16))`，线程布局为 `AtomLayoutdKV`，排列为 `permutation_mnk=(AtomLayoutdKV[0] * 16, AtomLayoutdKV[1] * 16, 16)`。 [flash_bwd.py 第 316 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L316)

<a id="args-8edd8fabee150a"></a> `FlashAttentionBackwardSm80._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, cutlass.Float32, (16, 8, 16))`，线程布局为 `AtomLayoutdQ`，排列为 `permutation_mnk=(AtomLayoutdQ[0] * 16, AtomLayoutdQ[1] * 16, 16)`。 [flash_bwd.py 第 322 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L322)

<a id="args-a43ac3f18545f9"></a> `FlashAttentionForwardSm80._get_tiled_mma`：atom为 `warp.MmaF16BF16Op(self.dtype, Float32, (16, 8, 16))`，线程布局为 `(self.num_threads // 32, 1, 1)`，排列为 `permutation_mnk=(self.num_threads // 32 * 16, 16, 16)`。 [flash_fwd.py 第 589 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L589)

<a id="args-a1f2b4bdf199e5"></a> `GatedDeltaNetChunkedKernel.__call__`：atom为 `_mma_op(self.mma_tiler_kv, OperandMajorMode.K, OperandMajorMode.MN, tcgen05.OperandSource.TMEM)`。 [gated_delta_net_chunked.py 第 573 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L573)

<a id="args-6979ed422df085"></a> `GatedDeltaNetChunkedKernel.__call__`：atom为 `_mma_op(self.mma_tiler_qk, OperandMajorMode.K, OperandMajorMode.K, tcgen05.OperandSource.SMEM)`。 [gated_delta_net_chunked.py 第 537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L537)

<a id="args-d8e99805efac1e"></a> `GatedDeltaNetChunkedKernel.__call__`：atom为 `_mma_op(self.mma_tiler_qkv, OperandMajorMode.K, OperandMajorMode.K, tcgen05.OperandSource.TMEM)`。 [gated_delta_net_chunked.py 第 555 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L555)

<a id="args-b1a1434ee0d905"></a> `GatedDeltaNetChunkedKernel.__call__`：atom为 `_mma_op(self.mma_tiler_qkv, OperandMajorMode.MN, OperandMajorMode.K, tcgen05.OperandSource.SMEM)`。 [gated_delta_net_chunked.py 第 564 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L564)

<a id="args-6a35d4239df83a"></a> `GatedDeltaNetChunkedKernel.__call__`：atom为 `_mma_op(self.mma_tiler_qs, OperandMajorMode.K, OperandMajorMode.K, tcgen05.OperandSource.TMEM)`。 [gated_delta_net_chunked.py 第 546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L546)

<a id="args-18c86777fc5670"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：atom为 `mma_atom`，线程布局为 `cute.make_layout((1, 1, 1))`，排列为 `permutation_mnk=(16, 16, 16)`。 [gated_delta_net_chunked.py 第 2758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2758)

<a id="args-b1a12f6c4aa557"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：atom为 `mma_atom`，线程布局为 `cute.make_layout((1, 1, 1))`，排列为 `permutation_mnk=(16, 32, 32)`。 [gated_delta_net_chunked.py 第 2849 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2849)

<a id="args-88e1dd749543ca"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：atom为 `mma_atom`，线程布局为 `cute.make_layout((1, 1, 1))`。 [gated_delta_net_chunked.py 第 2651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2651)

<a id="args-0f62e86715f575"></a> `GemmGatedSm120Mixin.epi_make_aux_out_tiled_copy_r2s`：atom为 `op`，线程布局为 `tC`，排列为 `permutation_mnk=permutation_mnk`。 [gemm_act.py 第 336 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L336)

<a id="args-5b41e18c8392e6"></a> `GemmSm120._setup_tiled_mma`：atom为 `op`，线程布局为 `tC`，排列为 `permutation_mnk=permutation_mnk`。 [gemm_sm120.py 第 143 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L143)

<a id="args-10c4e05092d34f"></a> `GemmSm80._setup_tiled_mma`：atom为 `op`，线程布局为 `tC`，排列为 `permutation_mnk=permutation_mnk`。 [gemm_sm80.py 第 134 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L134)

<a id="args-7185120b0e624b"></a> `GemmSm90._setup_tiled_mma`：atom为 `cute.make_mma_atom(self.tiled_mma.op)`，线程布局为 `self.atom_layout_mnk`，排列为 `permutation_mnk=(None, permutation_n, None)`。 [gemm_sm90.py 第 284 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L284)

<a id="args-cb2896e0ae0a19"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`，排列为 `permutation_mnk=mma_tiler`。 [kda_fully_fused_sm100_wip.py 第 5149 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5149)

<a id="args-0627de6ee3e2e7"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`，排列为 `permutation_mnk=mma_tiler1`。 [kda_fully_fused_sm100_wip.py 第 5279 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5279)

<a id="args-530a30af90743c"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`，排列为 `permutation_mnk=mma_tiler2`。 [kda_fully_fused_sm100_wip.py 第 5284 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5284)

<a id="args-defe648e3a909c"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`。 [kda_fully_fused_sm100_wip.py 第 5012 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5012)

<a id="args-e917ba66cee68a"></a> `KDAChunkwise.kernel`：atom为 `mma_op`，线程布局为 `atom_layout_mnk=(1, 2, 1)`，排列为 `permutation_mnk=self.qk_kk_subchunk_mma_tiler`。 [kda_fully_fused_sm100_wip.py 第 3365 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3365)

<a id="args-e498e5ee3616bb"></a> `KDAChunkwise.kernel`：atom为 `mma_op`，线程布局为 `atom_layout_mnk=(4, 1, 1)`，排列为 `permutation_mnk=self.qk_mma_tiler`。 [kda_fully_fused_sm100_wip.py 第 3402 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3402)

<a id="args-aa32808d817171"></a> `KDAChunkwise.kernel`：atom为 `mma_op`，线程布局为 `atom_layout_mnk=(4, 1, 1)`，排列为 `permutation_mnk=self.qk_mma_tiler_half`。 [kda_fully_fused_sm100_wip.py 第 2261 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2261)

<a id="args-d61b0cc3094acc"></a> `LinearAttentionChunkwiseDecay.kernel`：atom为 `mma_op_half`，线程布局为 `atom_layout_mnk=(4, 1, 1)`，排列为 `permutation_mnk=k_s2r_tiler_half`。 [lightning_attn_sm100.py 第 1154 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1154)

<a id="args-5e6e066a6eb49e"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`，排列为 `permutation_mnk=mma_tiler`。 [inv.py 第 350 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L350)

<a id="args-8ca38559df8da9"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`，排列为 `permutation_mnk=mma_tiler1`。 [inv.py 第 466 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L466)

<a id="args-6b040157d77351"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`，排列为 `permutation_mnk=mma_tiler2`。 [inv.py 第 471 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L471)

<a id="args-839f4451284e57"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：atom为 `mma_atom`，线程布局为 `atom_layout_mnk=(1, 1, 1)`。 [inv.py 第 220 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L220)

<a id="args-5b3dad8a95904e"></a> `MoEDynamicKernel._setup_attributes`：atom为 `mma_op`，线程布局为 `atom_layout`，排列为 `permutation_mnk=permutation_mnk`。 [moe_dynamic_kernel.py 第 347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L347)

<a id="args-0af555def79c57"></a> `MoEMicroKernel._setup_attributes`：atom为 `mma_op`，线程布局为 `atom_layout`，排列为 `permutation_mnk=permutation_mnk`。 [moe_micro_kernel.py 第 532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L532)

<a id="args-54690071c4009c"></a> `MoEStaticKernel._setup_attributes`：atom为 `mma_op`，线程布局为 `atom_layout`，排列为 `permutation_mnk=permutation_mnk`。 [moe_static_kernel.py 第 502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L502)

<a id="args-1bf787f4a2f660"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_blockscaled_trivial_tiled_mma`：atom为 `cute.make_mma_atom(mma_op)`。 [dense_blockscaled_gemm_sm103.py 第 1744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1744)

<a id="args-965a1af39ded46"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：atom为 `mma_atom_4w`，线程布局为 `cute.make_layout((4, 1, 1))`，排列为 `permutation_mnk=tile_shape_kk`。 [delta_rule_sm120.py 第 755 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L755)

<a id="args-039f64c1efc19f"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：atom为 `mma_atom_4w`，线程布局为 `cute.make_layout((4, 1, 1))`，排列为 `permutation_mnk=tile_shape_qk`。 [delta_rule_sm120.py 第 752 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L752)

<a id="args-a794bde048fa15"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：atom为 `mma_atom_8w`，线程布局为 `cute.make_layout((8, 1, 1))`，排列为 `permutation_mnk=tile_shape_newv`。 [delta_rule_sm120.py 第 769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L769)

<a id="args-424aa51e3d022f"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：atom为 `mma_atom_8w`，线程布局为 `cute.make_layout((8, 1, 1))`，排列为 `permutation_mnk=tile_shape_o1`。 [delta_rule_sm120.py 第 760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L760)

<a id="args-8306d211237ad5"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：atom为 `mma_atom_8w`，线程布局为 `cute.make_layout((8, 1, 1))`，排列为 `permutation_mnk=tile_shape_o2`。 [delta_rule_sm120.py 第 763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L763)

<a id="args-7389bcded9b4ec"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：atom为 `mma_atom_8w`，线程布局为 `cute.make_layout((8, 1, 1))`，排列为 `permutation_mnk=tile_shape_sk`。 [delta_rule_sm120.py 第 766 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L766)

<a id="args-9b4b551ba2dc28"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：atom为 `warp.MmaF16BF16Op(self.dtype, self.acc_dtype, (16, 8, 16))`，线程布局为 `cute.make_layout((8, 1, 1))`，排列为 `permutation_mnk=(self.D, self.D, self.BLK_KV)`。 [delta_rule_sm120.py 第 1221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1221)

<a id="args-90ddd2716a0a49"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：atom为 `mma_atom_newv`，线程布局为 `cute.make_layout((2, 1, 1))`。 [delta_rule_sm90.py 第 774 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L774)

<a id="args-6f4b57e664847f"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：atom为 `mma_atom_o1`，线程布局为 `cute.make_layout((2, 1, 1))`。 [delta_rule_sm90.py 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L771)

<a id="args-acfee5b8df2415"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：atom为 `mma_atom_o2`，线程布局为 `cute.make_layout((2, 1, 1))`。 [delta_rule_sm90.py 第 772 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L772)

<a id="args-00f59263a57952"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：atom为 `mma_atom_sk`，线程布局为 `cute.make_layout((2, 1, 1))`。 [delta_rule_sm90.py 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L773)

<a id="args-e0662c3393ab2e"></a> `host_function`：atom为 `op`。 [dense_gemm_2.py 第 320 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L320)

<a id="args-b5fd28d9bf1ae6"></a> `make_tiled_mma_for_arch`：atom为 `op`，线程布局为 `tC`，排列为 `permutation_mnk=permutation_mnk`。 [mma.py 第 129 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L129)

<a id="args-34e8f1040120d8"></a> `sgemm_host`：atom为 `mma_op`，线程布局为 `atom_layout_mnk=mma_atoms_layout`。 [mma_atom.py 第 156 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L156)

[返回cute.make_tiled_mma 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
