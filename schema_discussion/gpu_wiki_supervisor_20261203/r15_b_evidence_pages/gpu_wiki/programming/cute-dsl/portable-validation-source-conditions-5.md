# PORTABLE · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d86b3a51b8e2e"></a> `GemmGatedMixin.epi_to_underlying_arguments`。断言要求 `cutlass.utils.LayoutEnum.from_tensor(args.mAuxOut).is_n_major_c()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L228)

<a id="rule-0bc52e80af3e9"></a> `GemmGatedMixin.epi_to_underlying_arguments`。断言要求 （`self.d_layout` 对象是 `None`） 或 （`self.d_layout.is_n_major_c()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L227)

<a id="rule-05a64501b6bba"></a> `GemmGatedMixin.epi_to_underlying_arguments`。分支 `self.arch == 90`。断言要求 `self.cta_tile_shape_mnk[1] % 32` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L230)

<a id="rule-aa7e912e62826"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`。断言要求 `op_type` 属于 `['load', 'store', 'add']`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L706)

<a id="rule-8d481f1f8782d"></a> `GroupedQueryAttentionDecode.__call__`。断言要求 `blk_tile_s % mma_tile_m` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L266)

<a id="rule-0280f27543b93"></a> `GroupedQueryAttentionDecode.__call__`。断言要求 `k_bshd.dtype` 等于 `v_bshd.dtype` 等于 `mma_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L244)

<a id="rule-79092e95916bc"></a> `GroupedQueryAttentionDecode.__call__`。断言要求 `mma_tile_n % blk_tile_n` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L267)

<a id="rule-16724e43eaaf8"></a> `GroupedQueryAttentionDecode.__call__`。断言要求 `tmem_alloc_cols` 不超过 `tmem_capacity_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L309)

<a id="rule-485e12b9924e9"></a> `GroupedQueryAttentionDecode.__call__`。断言要求 （`l_bsh` 对象是 `None`） 或 （`l_bsh.dtype` 等于 `acc_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L414)

<a id="rule-e8aea50bf0f00"></a> `GroupedQueryAttentionDecode.__call__`。分支 `cutlass.const_expr(self.do_kernel_red)`。断言要求 `m_bsh.dtype` 等于 `m_partial_bsh.dtype` 等于 `l_partial_bsh.dtype` 等于 `o_partial_bshd.dtype` 等于 `acc_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L419)

<a id="rule-45e543fc0e5b1"></a> `GroupedQueryAttentionDecode.__init__`。断言要求 `grouped_head_tile * prediction_tile` 属于 `(1, 2, 4, 8, 16, 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L91)

<a id="rule-63734a2fa351f"></a> `GroupedQueryAttentionDecode.__init__`。断言要求 `self.do_kernel_red ^ self.do_atomic_red ^ self.do_none_red`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L93)

<a id="rule-7fb5a78d532ae"></a> `GroupedQueryAttentionDecode.__init__`。断言要求 （`headdim` 大于 `0`） 且 （`headdim % 64` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L90)

<a id="rule-c2bced8142336"></a> `GroupedQueryAttentionDecode.__init__`。断言要求 （`sequence_tile` 大于 `0`） 且 （`sequence_tile % 128` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L92)

<a id="rule-7c57477435a37"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `TypeError` 的分支条件为 `qkv_dtype` 对象是 `cutlass.Float8E4M3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L106)

<a id="rule-8cca4681d540d"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `TypeError` 的分支条件为 （`self.do_atomic_red`） 且 （`o_dtype` 不属于 `(Float32, BFloat16, Float16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L142)

<a id="rule-411b78d9b0e8b"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 `0` 小于 `s_k` 小于 `s_q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L117)

<a id="rule-8561f8ee8f1a7"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 `b_k` 不等于 `b_q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L133)

<a id="rule-8096e7c4a4e44"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 `h_q % h_k` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L114)

<a id="rule-a93b9d979aa4b"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 以下条件不成立（`d_q` 等于 `d_k` 等于 `self.headdim`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L109)

<a id="rule-ba30508c9f49e"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 （`self.do_atomic_red`） 且 （`kv_splits` 不属于 `(1, 2, 4, 8, 16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L137)

<a id="rule-f0852faf5d971"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 （`self.do_none_red`） 且 （`kv_splits` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L147)

<a id="rule-8587d0507cdc7"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 （`self.tma_mask`） 且 （`0` 小于 `s_k` 小于 `8`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L128)

<a id="rule-c715cfc210a47"></a> `GroupedQueryAttentionDecode.can_implement`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`self.tma_mask`）） 且 （`s_q` 大于 `self.sequence_tile`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L123)

<a id="rule-c6d15419d6b31"></a> `GroupedQueryAttentionDecode.decode`。断言要求 `init_warp` 小于 `self.threads_per_cta // warp_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L844)

<a id="rule-645b94eb15ca3"></a> `GroupedQueryAttentionDecode.decode`。断言要求 `mma_tma_regs + softmax_regs * 2 + correction_regs` 不超过 `max_hw_regs_per_wg_thread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L598)

<a id="rule-177c4a9833a88"></a> `GroupedQueryAttentionDecode.decode`。断言要求 `self.threads_per_cta` 等于 `warpgroup_id * warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L586)

<a id="rule-3451de21ff47e"></a> `GroupedQueryAttentionDecode.decode`。断言要求 `tmem_offset` 不超过 `tmem_alloc_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L869)

<a id="rule-519949ea5a48c"></a> `GroupedQueryAttentionDecodePaged.__call__`。断言要求 `blk_tile_s % mma_tile_m` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L222)

<a id="rule-8fa55edbe1d92"></a> `GroupedQueryAttentionDecodePaged.__call__`。断言要求 `k_bshd.dtype` 等于 `v_bshd.dtype` 等于 `mma_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L199)

<a id="rule-f9b9d40a688f7"></a> `GroupedQueryAttentionDecodePaged.__call__`。断言要求 `mma_tile_n % blk_tile_n` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L223)

<a id="rule-a7b947f824ce5"></a> `GroupedQueryAttentionDecodePaged.__call__`。断言要求 `tmem_alloc_cols` 不超过 `tmem_capacity_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L267)

<a id="rule-013dd83260973"></a> `GroupedQueryAttentionDecodePaged.__call__`。断言要求 （`l_bsh` 对象是 `None`） 或 （`l_bsh.dtype` 等于 `acc_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L396)

<a id="rule-3a9712f64dba7"></a> `GroupedQueryAttentionDecodePaged.__call__`。分支 `cutlass.const_expr(self.do_kernel_red)`。断言要求 `m_bsh.dtype` 等于 `m_partial_bsh.dtype` 等于 `l_partial_bsh.dtype` 等于 `o_partial_bshd.dtype` 等于 `acc_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L401)

<a id="rule-bb285ba7be177"></a> `GroupedQueryAttentionDecodePaged.__init__`。断言要求 `grouped_head_tile * prediction_tile` 属于 `(1, 2, 4, 8, 16, 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L110)

<a id="rule-33697c5c63ef8"></a> `GroupedQueryAttentionDecodePaged.__init__`。断言要求 `page_size` 属于 `(8, 16, 32, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L112)

<a id="rule-89741623010c9"></a> `GroupedQueryAttentionDecodePaged.__init__`。断言要求 `self.do_kernel_red ^ self.do_atomic_red ^ self.do_none_red`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L114)

<a id="rule-9fa71b01bd9c3"></a> `GroupedQueryAttentionDecodePaged.__init__`。断言要求 `self.softmax_warpgroups` 属于 `(1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L113)

<a id="rule-9c8389efe71df"></a> `GroupedQueryAttentionDecodePaged.__init__`。断言要求 （`headdim` 大于 `0`） 且 （`headdim % 64` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L109)

<a id="rule-e200ea4c09b3e"></a> `GroupedQueryAttentionDecodePaged.__init__`。断言要求 （`sequence_tile` 大于 `0`） 且 （`sequence_tile % 128` 等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L111)

<a id="rule-f690b0bf9ac5a"></a> `GroupedQueryAttentionDecodePaged.can_implement`。抛出 `ValueError` 的分支条件为 （`threshold_scale_factor` 对象不同于 `None`） 且 （以下条件不成立（`threshold_scale_factor` 大于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L122)

<a id="rule-387d56f32bbc1"></a> `GroupedQueryAttentionDecodePaged.decode`。断言要求 `init_warp` 不超过 `self.threads_per_cta // warp_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L909)

<a id="rule-6d33c9bd04f20"></a> `GroupedQueryAttentionDecodePaged.decode`。断言要求 `mma_tma_regs + softmax_regs * softmax_warpgroups + correction_regs` 不超过 `max_hw_regs_per_wg_thread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L611)

<a id="rule-ec2561841ccd8"></a> `GroupedQueryAttentionDecodePaged.decode`。断言要求 `pt_stages` 大于 `prefetch_iters + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L926)

<a id="rule-f95e69b06398b"></a> `GroupedQueryAttentionDecodePaged.decode`。断言要求 `self.threads_per_cta` 等于 `warpgroup_id * warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L597)

<a id="rule-30cffce65f4ce"></a> `GroupedQueryAttentionDecodePaged.decode`。断言要求 `softmax_warpgroups` 属于 `(1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L593)

<a id="rule-afd782177030c"></a> `GroupedQueryAttentionDecodePaged.decode`。断言要求 `tmem_offset` 不超过 `tmem_alloc_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L949)

<a id="rule-beda1ddcf175d"></a> `GroupedQueryAttentionDecodePaged.decode`。分支 `非（exit_early）；非（warp_idx == tma_qk_warp_id）；非（warp_idx == tma_vo_warp_id）；非（warp_idx == mma_kq_warp_id）；非（warp_idx == mma_vp_warp_id）；warpgroup_idx in softmax_warpgroup_ids`。断言要求 以下条件不成立（（`enable_blasst`） 且 （`softmax_warpgroups` 不等于 `1`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1374)

<a id="rule-09d47618e87b4"></a> `HadamardTransform.__call__`。断言要求 `mO.element_type` 等于 `plan.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L639)

<a id="rule-398ff3476d245"></a> `HadamardTransform.__call__`。断言要求 `mX.element_type` 等于 `plan.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L638)

<a id="rule-544d390cb7c5f"></a> `HadamardTransformPlan.__init__`。断言要求 `2` 不超过 `N` 不超过 `_MAX_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L338)

<a id="rule-a77c3f9891c84"></a> `HadamardTransformPlan.__init__`。断言要求 `rows_per_block * self.threads_per_transform` 不超过 `1024`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L366)

<a id="rule-82d63286a9c40"></a> `HadamardTransformPlan.__init__`。断言要求 `rows_per_block` 至少为 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L365)

<a id="rule-a41f234d5ae7f"></a> `HadamardTransformPlan.__init__`。断言要求 `self.N_padded % ept` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L347)

<a id="rule-7312d3b7c47ff"></a> `HadamardTransformPlan.__init__`。断言要求 `self.N_padded` 不超过 `_MAX_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L342)

<a id="rule-09a81c106cb18"></a> `HadamardTransformPlan.__init__`。断言要求 `self.copy_vecsize & self.copy_vecsize - 1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L360)

<a id="rule-5857b63bdd008"></a> `HadamardTransformPlan.__init__`。断言要求 `self.ept % self.vecsize` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L361)

<a id="rule-e8456114feadc"></a> `HadamardTransformPlan.__init__`。断言要求 `self.log_ept` 等于 `self.log_n - self.log_threads_per_transform`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L379)

<a id="rule-f712d95a2c076"></a> `HadamardTransformPlan.__init__`。断言要求 `self.vecsize & self.vecsize - 1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L359)

<a id="rule-d4bfadab0b06e"></a> `HadamardTransformPlan.__init__`。断言要求 （`ept` 至少为 `1`） 且 （`ept & ept - 1` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L346)

<a id="rule-5a9a7d1c09d0b"></a> `HadamardTransformPlan.__init__`。断言要求 （`self.threads_per_transform` 至少为 `1`） 且 （`self.threads_per_transform & self.threads_per_transform - 1` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L350)

<a id="rule-f0ca0c081e965"></a> `HadamardTransformPlan._compute_bit_orders`。断言要求 `bit_shift` 不超过 `len(order.v)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L476)

<a id="rule-d58f1ca5103a3"></a> `HadamardTransformPlan._compute_bit_orders`。断言要求 `sorted(consumed_bits)` 等于 `list(range(self.log_n))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L492)

<a id="rule-915d40bc8f82a"></a> `ImmutableSysPath.mutating_method`。抛出 `RuntimeError` 的分支条件为 （`frame`） 且 （`hasattr(frame, 'f_locals')`） 且 （`'__file__'` 属于 `frame.f_locals`） 且 （`frame.f_locals['__file__'].startswith(str(project_root))`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/conftest.py#L76)

<a id="rule-c8b21a62388ca"></a> `ImmutableSysPath.mutating_method`。抛出 `RuntimeError` 的分支条件为 （`frame`） 且 （`hasattr(frame, 'f_locals')`） 且 （`'__file__'` 属于 `frame.f_locals`） 且 （`frame.f_locals['__file__'].startswith(str(project_root))`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/conftest.py#L76)

<a id="rule-6c791f413f5e2"></a> `ImmutableSysPath.mutating_method`。抛出 `RuntimeError` 的分支条件为 （`frame`） 且 （`hasattr(frame, 'f_locals')`） 且 （`'__file__'` 属于 `frame.f_locals`） 且 （`frame.f_locals['__file__'].startswith(str(project_root))`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/conftest.py#L90)

<a id="rule-81e52d14f4da8"></a> `IndexFirstAxis.backward`。断言要求 `grad_output.ndim` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L29)

<a id="rule-501023edf6ec7"></a> `IndexFirstAxis.backward`。断言要求 `grad_output.ndim` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L29)

<a id="rule-5c0dc2a91fac5"></a> `IndexFirstAxis.forward`。断言要求 `input.ndim` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L17)

<a id="rule-5514d6ee598c4"></a> `IndexFirstAxis.forward`。断言要求 `input.ndim` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L17)

<a id="rule-3dd5e32cc0c9f"></a> `IndexPutFirstAxis.forward`。断言要求 `indices.ndim` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L48)

<a id="rule-3de9d568a699b"></a> `IndexPutFirstAxis.forward`。断言要求 `indices.ndim` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L48)

<a id="rule-bee1e696f63a6"></a> `IndexPutFirstAxis.forward`。断言要求 `values.ndim` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L49)

<a id="rule-b0fcbd7dc38fd"></a> `IndexPutFirstAxis.forward`。断言要求 `values.ndim` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L49)

<a id="rule-775015ddef708"></a> `JITPersistentCache.__contains__`。返回 `True` 的分支条件为 `JITCache.__contains__(self, key)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cache_utils.py#L200)

<a id="rule-20f01312d4321"></a> `JITPersistentCache.__contains__`。返回 `True` 的分支条件为 `JITCache.__contains__(self, key)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/cache_utils.py#L207)

<a id="rule-8c513c706c749"></a> `JITPersistentCache.__contains__`。返回 `True` 的分支条件为 `JITCache.__contains__(self, key)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cache_utils.py#L206)

<a id="rule-1ec2cc749a966"></a> `JITPersistentCache._try_load_from_storage`。返回 `True` 的分支条件为 `obj_path.exists()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cache_utils.py#L222)

<a id="rule-7473ae10069be"></a> `JITPersistentCache._try_load_from_storage`。返回 `True` 的分支条件为 `obj_path.exists()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/cache_utils.py#L229)

<a id="rule-5bb16c5fa55a4"></a> `JITPersistentCache._try_load_from_storage`。返回 `True` 的分支条件为 `obj_path.exists()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cache_utils.py#L228)

<a id="rule-824dd40e25e27"></a> `MLAComputeRole.softmax`。分支 `cutlass.const_expr(self.warps_in_n == 2)`。断言要求 `self.softmax_exchange_sync_bar` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L343)

<a id="rule-bced112995d8d"></a> `MLACorrectionRole.epilogue`。分支 `cutlass.const_expr(self.warps_in_n == 2)`。断言要求 `self.epilogue_exchange_sync_bar` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L472)

<a id="rule-45a6788dce6a0"></a> `MLACorrectionRole.run`。分支 `k_tile_count > 0；k_tile_count == 0；cutlass.const_expr(self.per_iteration_mma_o)；cutlass.const_expr(self.warps_in_n == 2)`。断言要求 `self.epilogue_exchange_sync_bar` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L581)

<a id="rule-e9bdb20953301"></a> `MLAStaticTileScheduler.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `13`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L278)

<a id="rule-5dcc8b5243d06"></a> `MLAStaticTileScheduler.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `13`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/mla_persistent.py#L240)

<a id="rule-14e69d3a053a4"></a> `MatmulSpec.__init__`。断言要求 `A.shape[1]` 等于 `B.shape[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L741)

<a id="rule-91b4980db1f96"></a> `MatmulSpec.bind_mma`。断言要求 `cta_group` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L887)

<a id="rule-e33509137dcd2"></a> `MatmulSpec.bind_mma`。断言要求 `source` 属于 `('SS', 'RS')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L888)

<a id="rule-790c9b2e0aa1c"></a> `MatmulSpec.bind_mma`。分支 `arch.major in [10, 11]`。断言要求 `thr` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L847)

<a id="rule-44e7e58708793"></a> `MatmulSpec.bind_mma`。分支 `arch.major in [10, 11]；phys.A.tmem is not None`。断言要求 `tmem_A_ptr` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L850)

<a id="rule-3c047ba229ea3"></a> `MatmulSpec.bind_mma`。分支 `arch.major in [10, 11]；非（not bind_operands）；phys.A.tmem is not None`。断言要求 `sA` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L865)

<a id="rule-c5b3cc6bf1334"></a> `MatmulSpec.bind_mma`。分支 `arch.major in [10, 11]；非（not bind_operands）；非（phys.A.tmem is not None）；tmem_A_ptr is not None`。断言要求 `sA` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L868)

<a id="rule-b2f26c5ae7b2b"></a> `MatmulSpec.bind_mma`。分支 `arch.major in [10, 11]；非（not bind_operands）；非（phys.A.tmem is not None）；非（tmem_A_ptr is not None）`。断言要求 `source` 不等于 `'TS'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L871)

<a id="rule-122bd0f34ab32"></a> `MatmulSpec.smem_view_A`。断言要求 `smem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1030)

<a id="rule-44b99d6a22579"></a> `MatmulSpec.smem_view_B`。断言要求 `smem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1042)

<a id="rule-1e0c8f9628567"></a> `MatmulSpec.tmem_view_A`。断言要求 `tmem` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1054)

<a id="rule-b719e3ab58902"></a> `MbarrierArrayWDropCount.__init__`。抛出 `ValueError` 的分支条件为 `self.arrive_count` 不超过 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L567)

<a id="rule-e3f9fbb6db37b"></a> `MbarrierArrayWDropCount.__init__`。抛出 `ValueError` 的分支条件为 `self.num_stages` 不超过 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L565)

<a id="rule-76cbd6d28a875"></a> `MbarrierArrayWDropCount.__init__`。抛出 `ValueError` 的分支条件为 （`self.op_type` 对象是 `PipelineOp.TmaLoad`） 且 （`self.tx_count` 小于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L569)

<a id="rule-4e2a3a99462b8"></a> `PackGQA.load_Q`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L160)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
