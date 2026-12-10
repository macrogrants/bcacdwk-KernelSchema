# PORTABLE · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-32158ca2bd7b7"></a> `FlashAttentionBackwardPostprocess.__init__`。断言要求 `arch // 10` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L55)

<a id="rule-621ee89b78111"></a> `FlashAttentionBackwardPostprocess.__init__`。断言要求 `arch // 10` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L55)

<a id="rule-befff9d6327ec"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `const_expr(self.arch // 10 in [8, 9, 12])`。断言要求 `self.num_threads` 等于 `tiled_mma.size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L129)

<a id="rule-caf33135e558a"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `const_expr(self.arch // 10 in [8, 9, 12])`。断言要求 `self.num_threads` 等于 `tiled_mma.size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L129)

<a id="rule-e8bdbb56897fe"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。断言要求 `self.tile_m * self.tile_hdim // async_copy_elems_accum % self.num_threads` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L145)

<a id="rule-c9ad41b7af8ef"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。断言要求 `self.tile_m * self.tile_hdim // async_copy_elems_accum % self.num_threads` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L145)

<a id="rule-684de937ca0f3"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；非（const_expr(self.arch // 10 == 9)）`。断言要求 `self.num_threads` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L171)

<a id="rule-d57abd54fddb7"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；非（const_expr(self.arch // 10 == 9)）`。断言要求 `self.num_threads` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L171)

<a id="rule-53ba750eb6ffc"></a> `FlashAttentionBackwardPostprocess.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L84)

<a id="rule-5cae81e08d3b1"></a> `FlashAttentionBackwardPostprocess.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L84)

<a id="rule-09a2fdd124631"></a> `FlashAttentionBackwardPostprocess.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L86)

<a id="rule-4718dfd7f61e5"></a> `FlashAttentionBackwardPostprocess.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L86)

<a id="rule-f902cb35de0b9"></a> `FlashAttentionBackwardPostprocess.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L88)

<a id="rule-a8e7069e4ad7b"></a> `FlashAttentionBackwardPostprocess.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L88)

<a id="rule-eaa26addf4eb2"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)`。断言要求 `num_reduce_threads % row_groups` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L417)

<a id="rule-a52753283fb18"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)`。断言要求 `num_stages % row_groups` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L416)

<a id="rule-5925bf3f7b866"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)`。断言要求 `num_reduce_threads % row_groups` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L417)

<a id="rule-e7b8cc963467b"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)`。断言要求 `num_stages % row_groups` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L416)

<a id="rule-79b650e83b644"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；非（const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)）；const_expr(self.arch // 10 in [8, 9, 12])`。断言要求 `cute.size(acc)` 等于 `cute.size(tdQsdQaccum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L512)

<a id="rule-ba08b0db57d36"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；非（const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)）；const_expr(self.arch // 10 in [8, 9, 12])`。断言要求 `cute.size(acc)` 等于 `cute.size(tdQsdQaccum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L512)

<a id="rule-98051189bf946"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mO.element_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L158)

<a id="rule-51618a4321036"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mO.element_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L144)

<a id="rule-1d59cf85a635f"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mPdPsum.element_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L160)

<a id="rule-d00833c3cfb78"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mPdPsum.element_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L146)

<a id="rule-4da738c6a9ccb"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(not mO.element_type == mdO.element_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L156)

<a id="rule-c188c9c1ca8ec"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(not mO.element_type == mdO.element_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L142)

<a id="rule-fa80ee046cff3"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mLSE is not None)`） 且 （`const_expr(mLSE.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L169)

<a id="rule-777ee6d8d091b"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mLSE is not None)`） 且 （`const_expr(mLSE.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L153)

<a id="rule-989b0296b19a3"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mLSE is not None)`） 且 （`const_expr(mLSElog2.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L155)

<a id="rule-2dc5663a1cbf1"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mLSElog2 is not None)`） 且 （`const_expr(mLSElog2.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L172)

<a id="rule-9b56c8adc0bdc"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mScaleP is not None)`） 且 （`const_expr(mRowMax.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L183)

<a id="rule-47369842fa4b6"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mScaleP is not None)`） 且 （`const_expr(mScaleP.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L181)

<a id="rule-9c949abb8cdeb"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdLSE is not None)`） 且 （`const_expr(mdLSE.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L175)

<a id="rule-c2c177a0480ca"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdLSE is not None)`） 且 （`const_expr(mdLSE.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L158)

<a id="rule-16a26c18a330a"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdQaccum is not None)`） 且 （`const_expr(mdQaccum.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L166)

<a id="rule-83e53acb771c2"></a> `FlashAttentionBackwardPreprocess.__call__`。抛出 `TypeError` 的分支条件为 （`const_expr(mdQaccum is not None)`） 且 （`const_expr(mdQaccum.element_type not in [Float32])`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L149)

<a id="rule-1283a326e39a0"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mLSE is not None)`。断言要求 `mLSElog2` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L151)

<a id="rule-0b6ed66fe17ae"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mScaleP is not None)`。断言要求 `mRowMax` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L179)

<a id="rule-8d3aba2f67617"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mScaleP is not None)`。断言要求 `self.nheads_major` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L177)

<a id="rule-09c57e576d675"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mScaleP is not None)`。断言要求 `self.pack_gqa` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L178)

<a id="rule-f65a0e13fc8b4"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mdQaccum is not None)`。断言要求 `self.nheads_major` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L162)

<a id="rule-158639b078e0d"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mdQaccum is not None)`。断言要求 `self.pack_gqa` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L163)

<a id="rule-df6932a1253e2"></a> `FlashAttentionBackwardPreprocess.__call__`。分支 `const_expr(mdQaccum is not None)`。断言要求 `self.use_padded_offsets` 对象是 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L164)

<a id="rule-7311c04dded2d"></a> `FlashAttentionBackwardPreprocess._setup_attributes`。断言要求 `self.tile_m * self.head_dim_padded // num_copy_elems_dQaccum % self.num_threads` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L128)

<a id="rule-1872e340bb033"></a> `FlashAttentionBackwardPreprocess._setup_attributes`。断言要求 `self.tile_m * self.head_dim_padded // num_copy_elems_dQaccum % self.num_threads` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L117)

<a id="rule-589494cb2fbc9"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L96)

<a id="rule-6ec7f57e96e15"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L85)

<a id="rule-77d7e8f5c3568"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L98)

<a id="rule-ad1e68bbaca67"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L87)

<a id="rule-506de746a23f6"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L100)

<a id="rule-cc13074f22feb"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L89)

<a id="rule-412e22d36c63e"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `num_threads` 小于 `tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L102)

<a id="rule-3ae2b4f98a31c"></a> `FlashAttentionBackwardPreprocess.can_implement`。返回 `False` 的分支条件为 `num_threads` 小于 `tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L91)

<a id="rule-80c263da6162b"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L392)

<a id="rule-573895e5e36c1"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L306)

<a id="rule-15d7996a4b4fa"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `tOgO.shape` 等于 `tOgdO.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L376)

<a id="rule-5bde992923f8a"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `tOgO.shape` 等于 `tOgdO.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L290)

<a id="rule-0f7d8bac29394"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mRowMax is not None)`。断言要求 `mLSE` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L445)

<a id="rule-d834bd0e690a8"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mRowMax is not None)`。断言要求 `self.tile_m` 不超过 `self.num_threads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L457)

<a id="rule-9b0b778ff1dc7"></a> `FlashAttentionBackwardSm80.__call__`。断言要求 （`mdQ_semaphore` 对象是 `None`） 且 （`mdK_semaphore` 对象是 `None`） 且 （`mdV_semaphore` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L391)

<a id="rule-f3754f0d51c3d"></a> `FlashAttentionBackwardSm80.__call__`。断言要求 （`mdQ_semaphore` 对象是 `None`） 且 （`mdK_semaphore` 对象是 `None`） 且 （`mdV_semaphore` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L397)

<a id="rule-8c920b94a2741"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `(非（cutlass.const_expr(self.qhead_per_kvhead == 1)）) and (cutlass.const_expr(not mdK_type == mdV_type == cutlass.Float32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L164)

<a id="rule-e82b08f8ca285"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `(非（cutlass.const_expr(self.qhead_per_kvhead == 1)）) and (cutlass.const_expr(not mdK_type == mdV_type == cutlass.Float32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L171)

<a id="rule-288d95da02801"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mCuSeqlensK_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L176)

<a id="rule-2e7e0e7984a33"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mCuSeqlensK_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L183)

<a id="rule-48b17a7979ef3"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mCuSeqlensQ_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L174)

<a id="rule-af7a1b2d87793"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mCuSeqlensQ_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L181)

<a id="rule-65bd0d70fd822"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mLSE_type not in [cutlass.Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L175)

<a id="rule-1d67b59ec9deb"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L173)

<a id="rule-a37b9228215f1"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mSeqUsedK_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L180)

<a id="rule-cf37f4aaf9ee0"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mSeqUsedK_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L187)

<a id="rule-69b3942bb21b1"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mSeqUsedQ_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L178)

<a id="rule-fa1319affea26"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mSeqUsedQ_type not in [None, cutlass.Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L185)

<a id="rule-83940a367826b"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mdPsum_type not in [cutlass.Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L177)

<a id="rule-fd635ab6dd7a0"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(mdQaccum_type not in [cutlass.Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L179)

<a id="rule-e676963ced1b6"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(not mLSE_type in [cutlass.Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L168)

<a id="rule-bbc9a91c13bf0"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(not mQ_type == mK_type == mV_type == mdO_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L158)

<a id="rule-0a4ba26c79bec"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(not mQ_type == mK_type == mV_type == mdO_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L165)

<a id="rule-81581d6910682"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(not mQ_type in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L166)

<a id="rule-c1ad729c99efb"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(not mdPsum_type in [cutlass.Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L170)

<a id="rule-e0498e88c73e8"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(not mdQaccum_type in [cutlass.Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L172)

<a id="rule-7f6ede9c462e8"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 （`cutlass.const_expr(self.qhead_per_kvhead == 1)`） 且 （`cutlass.const_expr(not mdK_type == mdV_type == mQ_type)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L161)

<a id="rule-c216c763a02e1"></a> `FlashAttentionBackwardSm80._check_type`。抛出 `TypeError` 的分支条件为 （`cutlass.const_expr(self.qhead_per_kvhead == 1)`） 且 （`cutlass.const_expr(not mdK_type == mdV_type == mQ_type)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L168)

<a id="rule-2518a2c3b646d"></a> `FlashAttentionBackwardSm80._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L181)

<a id="rule-ea67a4f8f27ad"></a> `FlashAttentionBackwardSm80._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L188)

<a id="rule-a5aa219652978"></a> `FlashAttentionBackwardSm80._setup_attributes`。断言要求 `self.num_threads % tQK_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L242)

<a id="rule-edd8aaac90b67"></a> `FlashAttentionBackwardSm80._setup_attributes`。断言要求 `self.num_threads % tQK_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L249)

<a id="rule-1bdd03590b720"></a> `FlashAttentionBackwardSm80._setup_attributes`。断言要求 `self.num_threads % tVdO_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L251)

<a id="rule-e1c83d7caa5ce"></a> `FlashAttentionBackwardSm80._setup_attributes`。断言要求 `self.num_threads % tVdO_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L258)

<a id="rule-a6298188fc01f"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L119)

<a id="rule-7fe43842e1085"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L126)

<a id="rule-3504a99251257"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L121)

<a id="rule-941ac547ef3ff"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L128)

<a id="rule-c627dbdf04c89"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L123)

<a id="rule-ad4ceb71b27ca"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L130)

<a id="rule-243ac9d0838ad"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `n_block_size % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L125)

<a id="rule-7ff50135717e2"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `n_block_size % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L132)

<a id="rule-484853f8cf9f2"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L127)

<a id="rule-439cd062e0de1"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L134)

<a id="rule-34da2649007f5"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `smem_usage` 大于 `smem_capacity`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L138)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
