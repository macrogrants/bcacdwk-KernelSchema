# cute.zipped_divide · 调用时的参数与作用域

将 tile 内坐标与余下 tile 坐标分组为两个 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-86dfce74693c89"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [dense_gemm_bf16_fp4_blackwell.py 第 1220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1220)

<a id="args-6b906ae6bcd775"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：原布局或 tensor为 `gC_mnl_slice`，tiler为 `self.epi_tile`。 [dense_gemm_bf16_fp4_blackwell.py 第 933 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L933)

<a id="args-7dc5c592bc1fb4"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：原布局或 tensor为 `cdQ`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2221 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2221)

<a id="args-7c3f0021c18910"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：原布局或 tensor为 `cdQ_local`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2224 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2224)

<a id="args-de5be666f385e2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：原布局或 tensor为 `gdQ`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2222 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2222)

<a id="args-84be971a155e15"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：原布局或 tensor为 `tdQtdQ`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2220 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2220)

<a id="args-92f23f7e3846f0"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：原布局或 tensor为 `cO`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1819 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1819)

<a id="args-835c2fb2d31e14"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：原布局或 tensor为 `gO`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1820 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1820)

<a id="args-a7682e6f83e45f"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：原布局或 tensor为 `tOtO`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1818 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1818)

<a id="args-fcfc2d66e969c5"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：原布局或 tensor为 `cO`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1738 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1738)

<a id="args-516307d04d4c3d"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：原布局或 tensor为 `tOtO`，tiler为 `epi_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1737 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1737)

<a id="args-27bb7279a88503"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`：原布局或 tensor为 `cta_v_map`，tiler为 `(page_tile_size, mma_tiler[1]) if is_k_load else (cta_mn, page_tile_size)`。 [mla_decode_fp16.py 第 795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L795)

<a id="args-601d1e57f3cdd3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`：原布局或 tensor为 `cta_v_map`，tiler为 `(page_tile_size, mma_tiler[1]) if is_k_load else (cta_mn, page_tile_size)`。 [mla_decode_fp8.py 第 906 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L906)

<a id="args-8ca9da930b3e65"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3211)

<a id="args-c888b16ffe4395"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：原布局或 tensor为 `mTensor`，tiler为 `(self.rows_per_cta, self.D)`。 [delta_rule_cp_sm90.py 第 1831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1831)

<a id="args-10496508108f62"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：原布局或 tensor为 `tma_tensor[None, None, head_idx, chunk_idx]`，tiler为 `(self.D, self.D)`。 [delta_rule_cp_sm90.py 第 1835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1835)

<a id="args-af7d2ba8ad050e"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：原布局或 tensor为 `mTensor`，tiler为 `(self.BLK, self.BLK)`。 [delta_rule_cp_sm90.py 第 693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L693)

<a id="args-32448e6945643f"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：原布局或 tensor为 `mTensor`，tiler为 `(self.D, self.BLK)`。 [delta_rule_cp_sm90.py 第 702 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L702)

<a id="args-fa017682273aa9"></a> `CPDeltaRulePrefillSm90.load_t_tma`：原布局或 tensor为 `mT`，tiler为 `(self.BLK_KV, self.BLK_KV)`。 [delta_rule_cp_sm90.py 第 2437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2437)

<a id="args-f977b22829287a"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：原布局或 tensor为 `mK`，tiler为 `(self.D, self.BLK)`。 [delta_rule_cp_sm90.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L76)

<a id="args-476b27dbec7f84"></a> `ColVecReduce.end_loop`：原布局或 tensor为 `cute.make_layout(gemm.cta_tile_shape_mnk[:2])`，tiler为 `epi_tile`。 [epi_ops.py 第 897 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L897)

<a id="args-7eb423a8a6aabc"></a> `CollectiveStoreTma.partition_sd`：原布局或 tensor为 `mO`，tiler为 `(self.D, self.BLK_Q)`。 [collective_store_tma.py 第 85 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L85)

<a id="args-ef902ddb400a31"></a> `DenseGemmKernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2307)

<a id="args-653bc804bf59f6"></a> `DenseGemmKernel._thrfrg_SFA`：原布局或 tensor为 `t_tensor`，tiler为 `a_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L585)

<a id="args-c2624881b2ad27"></a> `DenseGemmKernel._thrfrg_SFA`：原布局或 tensor为 `tv_tensor`，tiler为 `thr_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 598 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L598)

<a id="args-906a58924e24f7"></a> `DenseGemmKernel._thrfrg_SFB`：原布局或 tensor为 `t_tensor`，tiler为 `a_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L618)

<a id="args-3c04f8672d495c"></a> `DenseGemmKernel._thrfrg_SFB`：原布局或 tensor为 `tv_tensor`，tiler为 `thr_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L631)

<a id="args-e6b8b97adbc1e2"></a> `DenseGemmKernel.kernel`：原布局或 tensor为 `gC_mnl_slice`，tiler为 `self.epi_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1596)

<a id="args-d7a753a58011dd"></a> `GemmBase.epilogue`：原布局或 tensor为 `cute.make_layout(self.cta_tile_shape_mnk[:2])`，tiler为 `epi_tile`。 [gemm_base.py 第 111 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L111)

<a id="args-c5a9a47aabdbfd"></a> `GemmSm100.kernel`：原布局或 tensor为 `cute.make_layout(self.cta_tile_shape_mnk[:2])`，tiler为 `epi_tile`。 [gemm_sm100.py 第 1403 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1403)

<a id="args-f1d2adac397f3d"></a> `GemmSymmetricMixin.epilogue`：原布局或 tensor为 `cute.make_layout(self.cta_tile_shape_mnk[:2])`，tiler为 `epi_tile`。 [gemm_symmetric.py 第 91 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L91)

<a id="args-20717fca4ab77f"></a> `GemmTmaBase.epilog_gmem_copy_and_partition`：原布局或 tensor为 `gD`，tiler为 `epi_tile`。 [gemm_base.py 第 630 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L630)

<a id="args-4fe561a3066c09"></a> `MaskedSchedulerParams.__init__`：原布局或 tensor为 `c`，tiler为 `tiler=c_tiler`。 [grouped_gemm_masked_blackwell.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L121)

<a id="args-f12f7c98d84744"></a> `PersistentDenseGemmKernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [dense_gemm_persistent.py 第 1074 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1074)

<a id="args-a61a6d81a5983e"></a> `PersistentDenseGemmKernel.kernel`：原布局或 tensor为 `mA`，tiler为 `a_tiler_mk`。 [dense_gemm_cute_pipeline.py 第 567 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L567)

<a id="args-efc3f662604eff"></a> `PersistentDenseGemmKernel.kernel`：原布局或 tensor为 `mB`，tiler为 `b_tiler_nk`。 [dense_gemm_cute_pipeline.py 第 568 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L568)

<a id="args-dbaf7ef6630de6"></a> `PersistentDenseGemmKernel.kernel`：原布局或 tensor为 `tCgC_mc_slice`，tiler为 `(m_local_rank, self.mma_tiler[1])`。 [gemm_allreduce_two_shot.py 第 1458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1458)

<a id="args-3093621fc13040"></a> `RowVecReduce.end_loop`：原布局或 tensor为 `cute.make_layout(gemm.cta_tile_shape_mnk[:2])`，tiler为 `epi_tile`。 [epi_ops.py 第 1011 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1011)

<a id="args-931da2f842a2c0"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [dense_blockscaled_gemm_sm100.py 第 1854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1854)

<a id="args-89818cf6346f43"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [dense_blockscaled_gemm_sm103.py 第 2160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2160)

<a id="args-e5e4615241c68e"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：原布局或 tensor为 `mK`，tiler为 `(self.D, self.BLK_KV)`。 [delta_rule_sm120.py 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L495)

<a id="args-452dbe3a162cf5"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：原布局或 tensor为 `mQ`，tiler为 `(self.BLK_Q, self.D)`。 [delta_rule_sm120.py 第 520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L520)

<a id="args-9657c1cdc634fe"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：原布局或 tensor为 `mV`，tiler为 `(self.D, self.BLK_KV)`。 [delta_rule_sm120.py 第 545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L545)

<a id="args-5ad91c51a9089c"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：原布局或 tensor为 `mK`，tiler为 `(self.D, self.BLK_KV)`。 [delta_rule_sm90.py 第 484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L484)

<a id="args-0080c1d193e178"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：原布局或 tensor为 `mQ`，tiler为 `(self.BLK_Q, self.D)`。 [delta_rule_sm90.py 第 509 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L509)

<a id="args-3eb32568684c5e"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：原布局或 tensor为 `mV`，tiler为 `(self.D, self.BLK_KV)`。 [delta_rule_sm90.py 第 534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L534)

<a id="args-dc83dff3b4e05f"></a> `dQdQvGemmKernel._compute_grid`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1284 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1284)

<a id="args-898887da5c854c"></a> `host_function`：原布局或 tensor为 `c`，tiler为 `tiler=c_shape`。 [dense_gemm_6.py 第 722 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L722)

<a id="args-643b41a562c4d4"></a> `kernel`：原布局或 tensor为 `tCgC`，tiler为 `epi_tiler`。 [dense_gemm_2.py 第 222 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L222)

<a id="args-37e1add828358e"></a> `kernel`：原布局或 tensor为 `tCtAcc`，tiler为 `epi_tiler`。 [dense_gemm_2.py 第 220 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L220)

<a id="args-d0338de185ce63"></a> `make_paged_tiled_tma_atom`：原布局或 tensor为 `cta_v_map`，tiler为 `(page_tile_size, mma_tiler[1]) if is_k_load else (cta_mn, page_tile_size)`。 [collective_builder.py 第 271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L271)

<a id="args-6d5bbf949fe921"></a> `sm100_4x4x1_kernel_builder.kernel`：原布局或 tensor为 `bufferAcc`，tiler为 `(epi_tile, 1)`。 [dense_gemm_2sm.py 第 264 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L264)

<a id="args-ffffccf9f082cb"></a> `sm100_4x4x1_kernel_builder.kernel`：原布局或 tensor为 `mA`，tiler为 `(bM // cluster_layout_v_size, bK)`。 [dense_gemm_2sm.py 第 175 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L175)

<a id="args-a2dfa478cc9af0"></a> `sm100_4x4x1_kernel_builder.kernel`：原布局或 tensor为 `mA`，tiler为 `(bM, bK)`。 [dense_gemm_2sm.py 第 174 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L174)

<a id="args-a19fde28bfbabc"></a> `sm100_4x4x1_kernel_builder.kernel`：原布局或 tensor为 `mB`，tiler为 `(bN // cluster_layout_v_size, bK)`。 [dense_gemm_2sm.py 第 180 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L180)

<a id="args-cf6ae6aee2b41d"></a> `sm100_4x4x1_kernel_builder.kernel`：原布局或 tensor为 `mD`，tiler为 `(bM // cluster_layout_v_size, bN)`。 [dense_gemm_2sm.py 第 189 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L189)

[返回cute.zipped_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
