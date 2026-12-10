# PORTABLE · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-5095cec188ddc0"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。该输入/中间配置 `self.load_kv_stage` 从 `15 if self.seq_len_q == 1 else 7` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L289)

<a id="body-1bd340f9afcf82"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。该输入/中间配置 `self.load_pt_stage` 从 `4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L294)

<a id="body-f06881b79e3cf5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。该输入/中间配置 `self.load_q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L288)

<a id="body-0757d3ac1ef8b9"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._setup_attributes`。该输入/中间配置 `self.p_cor_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L292)

<a id="body-e23705886063fc"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__init__`。该输入/中间配置 `self.tmem_corr_stage_cols` 从 `4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L318)

<a id="body-b7d48e30e74e32"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。该输入/中间配置 `self.load_k_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L331)

<a id="body-b0b5b89aacd5cd"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。该输入/中间配置 `self.load_q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L330)

<a id="body-d13ec14e1f1ea0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。该输入/中间配置 `self.load_v_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L332)

<a id="body-5b9c4b3683f4ac"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._setup_attributes`。该输入/中间配置 `self.p_cor_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L335)

<a id="body-ed6b2578c1c5bc"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`。该输入/中间配置 `other_stage` 从 `(p_cor_producer_state.index + 1) % self.mma_s_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2857)

<a id="body-a8c5ef842ac89b"></a> `BoundMMASm100.gemm`。该输入/中间配置 `logical_B_stage` 从 `stage if const_expr(stage_B is None) else stage_B` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L720)

<a id="body-25bb753112f19e"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。该输入/中间配置 `dQaccum_reduce_stage` 从 `self.tile_hdim // self.dQ_reduce_ncol` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L170)

<a id="body-5e5e04f984b698"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。该输入/中间配置 `dQaccum_reduce_stage` 从 `self.tile_hdim // self.dQ_reduce_ncol` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L170)

<a id="body-2d8cf69f755391"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_hi` 从 `stage_idx // stage_stride` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L473)

<a id="body-c96ffac1773700"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_hi` 从 `stage_idx // stage_stride` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L473)

<a id="body-66c3dbafbcd592"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_idx` 从 `stage_group + stage_offset * stage_groups` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L436)

<a id="body-ba87f274c43d11"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_idx` 从 `stage_group + stage_offset * stage_groups` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L458)

<a id="body-91e0ba8e8a4d21"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_idx` 从 `stage_group + stage_offset * stage_groups` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L436)

<a id="body-4f48a9f2483d53"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_idx` 从 `stage_group + stage_offset * stage_groups` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L458)

<a id="body-42bf65394b9679"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_lo` 从 `stage_idx % stage_stride` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L472)

<a id="body-41c24e73d976d5"></a> `FlashAttentionBackwardPostprocess.kernel`。该输入/中间配置 `stage_lo` 从 `stage_idx % stage_stride` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L472)

<a id="body-ff0df8213f48f1"></a> `FlashAttentionForwardCombine.kernel`。该输入/中间配置 `stage_compute` 从 `0 if stage_compute == self.stages - 1 else stage_compute + 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L631)

<a id="body-439383a9ecc423"></a> `FlashAttentionForwardCombine.kernel`。该输入/中间配置 `stage_compute` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L610)

<a id="body-51a1957d9ad792"></a> `FlashAttentionForwardCombine.kernel`。该输入/中间配置 `stage_load` 从 `0 if stage_load == self.stages - 1 else stage_load + 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L624)

<a id="body-9c3305a4d4e422"></a> `FlashAttentionForwardCombine.kernel`。该输入/中间配置 `stage_load` 从 `self.stages - 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L609)

<a id="body-75fb82db50964d"></a> `GroupedQueryAttentionDecode.__call__`。该输入/中间配置 `mk_stage_bits` 从 `mma_tile_m * mma_tile_k * mma_dtype.width` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L315)

<a id="body-eb005324720a72"></a> `GroupedQueryAttentionDecode.__call__`。该输入/中间配置 `mn_stage_bits` 从 `mma_tile_m * mma_tile_n * mma_dtype.width` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L317)

<a id="body-c86985043832ca"></a> `GroupedQueryAttentionDecode.__call__`。该输入/中间配置 `nk_stage_bits` 从 `mma_tile_n * mma_tile_k * mma_dtype.width` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L316)

<a id="body-083aad7efc5631"></a> `GroupedQueryAttentionDecode.__call__`。该输入/中间配置 `pipe_stage_bits` 从 `mbarrier_bits * 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L314)

<a id="body-3e5426767c3368"></a> `GroupedQueryAttentionDecode.__call__`。该输入/中间配置 `tmem_s_stage_cols` 从 `tiles_sm * mma_tile_n` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L300)

<a id="body-0b817b2f6b4966"></a> `GroupedQueryAttentionDecode.decode`。该输入/中间配置 `kv_stage_bytes` 从 `mma_tile_m * mma_tile_k * k_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L710)

<a id="body-7131ad362ee95f"></a> `GroupedQueryAttentionDecodePaged.__call__`。该输入/中间配置 `mk_stage_bits` 从 `mma_tile_m * mma_tile_k * mma_dtype.width` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L273)

<a id="body-8b72d298af5e81"></a> `GroupedQueryAttentionDecodePaged.__call__`。该输入/中间配置 `mn_stage_bits` 从 `mma_tile_m * mma_tile_n * mma_dtype.width` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L275)

<a id="body-172f0f7d0f2da9"></a> `GroupedQueryAttentionDecodePaged.__call__`。该输入/中间配置 `nk_stage_bits` 从 `mma_tile_n * mma_tile_k * mma_dtype.width` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L274)

<a id="body-2814bc2f9ebc53"></a> `GroupedQueryAttentionDecodePaged.__call__`。该输入/中间配置 `pipe_stage_bits` 从 `mbarrier_bits * 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L272)

<a id="body-8e5d6adaae2932"></a> `GroupedQueryAttentionDecodePaged.__call__`。该输入/中间配置 `tmem_s_stage_cols` 从 `tiles_sm * mma_tile_n` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L258)

<a id="body-20522666dc3cab"></a> `GroupedQueryAttentionDecodePaged.decode`。该输入/中间配置 `kv_stage_bytes` 从 `mma_tile_m * mma_tile_k * k_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L747)

<a id="body-33e1c0ca231b22"></a> `MLAConfig.iterations_qk`。返回 `MLAConfig.iterations_qk` 中的 `self.iterations_qk_latent + self.iterations_qk_rope`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L106)

<a id="body-41d04a1b3c9631"></a> `MatmulSpec.smem_layout_A`。该输入/中间配置 `stage` 从 `stage if stage is not None else self.A.stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1003)

<a id="body-fefd52f993bf1f"></a> `MatmulSpec.smem_layout_B`。该输入/中间配置 `stage` 从 `stage if stage is not None else self.B.stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1012)

<a id="body-e90d57c9002e65"></a> `PersistentDenseGemmKernel._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_stage_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1746)

<a id="body-10d6c13866dd01"></a> `PersistentDenseGemmKernel._compute_stages`。该输入/中间配置 `c_bytes_per_stage` 从 `cute.size_in_bytes(c_dtype, c_smem_layout_staged_one) if use_tma_store else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1750)

<a id="body-a7ef78295cfb84"></a> `TmemOperandA.num_cols`。该输入/中间配置 `stage` 从 `self.stage if self.stage is not None else A.stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L176)

<a id="body-21613a3fb4cb83"></a> `TmemOperandA.view`。该输入/中间配置 `stage` 从 `self.stage if self.stage is not None else A.stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L191)

<a id="body-3bf877bfb2127b"></a> `_flash_attn_fwd`。该输入/中间配置 `q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L559)

<a id="body-b8d2affbde3a23"></a> `_flash_attn_fwd`。该输入/中间配置 `q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L390)

<a id="body-4b4cbdb63b6da2"></a> `_flash_attn_fwd`。该输入/中间配置 `q_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L492)

<a id="body-a1bac85369f09f"></a> `_flash_attn_fwd`。该输入/中间配置 `q_stage` 从 `2 if seqlen_q_packgqa > m_block_size else 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L388)

<a id="body-64606489506787"></a> `_flash_attn_fwd`。该输入/中间配置 `q_stage` 从 `2 if seqlen_q_packgqa > tile_m else 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L557)

<a id="body-b14e67e6369258"></a> `_flash_attn_fwd`。该输入/中间配置 `q_stage` 从 `2 if seqlen_q_packgqa > tile_m else 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L490)

<a id="body-79bad8459da0bc"></a> `_get_hw`。该输入/中间配置 `_hw_descriptors[device_capacity]` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/nvmmh_heuristic.py#L77)

<a id="body-7519ef64d67d4b"></a> `_get_num_sms`。该输入/中间配置 `device_id` 从 `torch.cuda.current_device() if device.index is None else device.index` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L68)

<a id="body-13daba29df2f92"></a> `expected_total_tiles_mha`。该输入/中间配置 `q_stage` 从 `2 if COMPUTE_CAPABILITY == 10 and seqlen_q > 128 else 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L100)

<a id="body-380b74452107a5"></a> `gemm_sm100`。该输入/中间配置 `stage_B` 从 `stage if cutlass.const_expr(stage_B is None) else stage_B` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L30)

<a id="body-e8955e529391b6"></a> `handle_block_sparse_empty_tile_correction_sm100`。该输入/中间配置 `gO_stage` 从 `gO[None, None, stage] if const_expr(gO is not None) else None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L831)

<a id="body-a04f9d6de63658"></a> `handle_block_sparse_empty_tile_correction_sm100`。该输入/中间配置 `stats[stage]` 从 `(row_sum_value, row_max_value, acc_flag)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L720)

<a id="body-06b5bd39b5e9a4"></a> `handle_block_sparse_empty_tile_correction_sm100`。该输入/中间配置 `stats[stage]` 从 `(row_sum_value, row_max_value, acc_flag)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L821)

<a id="body-2904494e9ab447"></a> `s2t_get_copy_fn.copy_s2t`。该输入/中间配置 `stage_coord` 从 `(None, None, None, None, stage_idx)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1056)

<a id="body-6bb59b6380fff9"></a> `test_blockscaled_gemm_python_interface`。该输入/中间配置 `supported_device_vers` 从 `[(10, 0), (10, 3)]` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L85)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
