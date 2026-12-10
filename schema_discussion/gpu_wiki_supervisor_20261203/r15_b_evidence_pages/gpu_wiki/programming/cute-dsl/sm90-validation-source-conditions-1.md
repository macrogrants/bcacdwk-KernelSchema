# SM90 · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2a995796029f6"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。断言要求 `self.tile_hdim % self.d_chunk` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L112)

<a id="rule-cd72630be74ab"></a> `FFPAAttnBwdDKDVSm90SplitD.__init__`。断言要求 `self.tile_hdimv % self.d_chunk` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L113)

<a id="rule-2f6de949abe44"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。抛出 `ValueError` 的分支条件为 （`head_dim` 不等于 `head_dim_v`） 或 （以下条件不成立（`256` 小于 `head_dim` 不超过 `384`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L101)

<a id="rule-857973a7a439b"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__init__`。断言要求 `self.d_chunk` 不超过 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L123)

<a id="rule-a8eefb3349429"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。断言要求 `self.d_chunk % 2` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L132)

<a id="rule-5e8d79a1751e1"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。断言要求 `self.tile_hdim % self.d_chunk` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L130)

<a id="rule-b966763ee7171"></a> `FFPAAttnBwdDQSm90SplitD.__init__`。断言要求 `self.tile_hdimv % self.d_chunk` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L131)

<a id="rule-c6279a0487e76"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。抛出 `ValueError` 的分支条件为 （`head_dim` 不等于 `head_dim_v`） 或 （以下条件不成立（`256` 小于 `head_dim` 不超过 `384`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L107)

<a id="rule-d61dd50680409"></a> `FFPAAttnBwdDQSm90SplitDD384.__init__`。断言要求 `self.d_chunk % 2` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L133)

<a id="rule-9329f82045193"></a> `FFPAAttnFwdSm90SplitD.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensK is not None and mCuSeqlensK.element_type != Int32)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L317)

<a id="rule-e461dc9e7cc52"></a> `FFPAAttnFwdSm90SplitD.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensQ is not None and mCuSeqlensQ.element_type != Int32)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L313)

<a id="rule-09cbc1b1bd6fd"></a> `FFPAAttnFwdSm90SplitD.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE is not None and mLSE.element_type != Float32)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L309)

<a id="rule-f8c24848fc189"></a> `FFPAAttnFwdSm90SplitD.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mQ.element_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L307)

<a id="rule-cba1fc93559e0"></a> `FFPAAttnFwdSm90SplitD.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ.element_type == mK.element_type == mV.element_type == mO.element_type)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L305)

<a id="rule-b0340f5e3d1fd"></a> `FFPAAttnFwdSm90SplitD.__call__`。断言要求 `mQ.element_type` 等于 `self.dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L318)

<a id="rule-91fde41564b72"></a> `FFPAAttnFwdSm90SplitD.__call__`。断言要求 `self.num_wg_mma` 等于 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L341)

<a id="rule-531b0d45cc80a"></a> `FFPAAttnFwdSm90SplitD.__init__`。断言要求 `self.num_stages_p` 至少为 `self.num_stages_k`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L164)

<a id="rule-58ad0202ff193"></a> `FFPAAttnFwdSm90SplitD.__init__`。断言要求 `self.tile_hdimv % 256` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L173)

<a id="rule-5a51b19b82f78"></a> `FFPAAttnFwdSm90SplitD.__init__`。断言要求 `self.tile_m` 等于 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L172)

<a id="rule-dec1579652d6e"></a> `FFPAAttnFwdSm90SplitD.__init__`。断言要求 以下条件不成立（`kv_same`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L128)

<a id="rule-74c3b3bb550c2"></a> `FFPAAttnFwdSm90SplitD.__init__`。断言要求 （`self.arch` 至少为 `Arch.sm_90`） 且 （`self.arch` 不超过 `Arch.sm_90a`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L141)

<a id="rule-cf309ab2f7c87"></a> `FFPAAttnFwdSm90SplitD.__init__`。断言要求 （以下条件不成立（`self.pack_gqa`）） 或 （`self.tile_m % self.qhead_per_kvhead` 等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L142)

<a id="rule-3dae2ff15d630"></a> `FFPAAttnFwdSm90SplitD._get_tiled_mma`。断言要求 `tiled_mma_pv.size` 等于 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L197)

<a id="rule-df1f1a5687fb0"></a> `FFPAAttnFwdSm90SplitD._get_tiled_mma`。断言要求 `tiled_mma_pv_epi.size` 等于 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L221)

<a id="rule-e1e0a0bc08741"></a> `FFPAAttnFwdSm90SplitD._get_tiled_mma`。断言要求 `tiled_mma_pv_wg1.size` 等于 `256`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L209)

<a id="rule-299e420c7607c"></a> `FFPAAttnFwdSm90SplitDD384Aware.__init__`。抛出 `ValueError` 的分支条件为 `head_dim` 不等于 `logical_head_dim_v`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d384_sm90.py#L38)

<a id="rule-ddc978146e9c7"></a> `FFPAAttnFwdSm90SplitDD384Aware.__init__`。抛出 `ValueError` 的分支条件为 以下条件不成立（`MIN_SUPPORTED_HEAD_DIM` 不超过 `head_dim` 不超过 `D384_AWARE_HEAD_DIM`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d384_sm90.py#L43)

<a id="rule-1e6201874be19"></a> `FlashAttentionBackwardSm90.__call__`。断言要求 `self.num_mma_threads + 128` 等于 `self.num_threads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L417)

<a id="rule-9b387a082faa4"></a> `FlashAttentionBackwardSm90.__call__`。断言要求 `self.num_mma_threads + 128` 等于 `self.num_threads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L408)

<a id="rule-963a3a21cd837"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.deterministic and self.qhead_per_kvhead > 1)`。断言要求 `mdK_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L407)

<a id="rule-a357c2a8f6744"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.deterministic and self.qhead_per_kvhead > 1)`。断言要求 `mdV_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L408)

<a id="rule-fd866c01c4ea7"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.deterministic)`。断言要求 `mdQ_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L404)

<a id="rule-8724a26faabfa"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.deterministic)`。断言要求 `mdQ_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L404)

<a id="rule-3839a60f846ea"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)`。断言要求 `self.num_mma_regs_wg0 + self.num_mma_regs_wg1 + self.num_producer_regs` 不超过 `REG_LIMIT`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L432)

<a id="rule-bee36501d63f9"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)`。断言要求 `self.num_mma_regs_wg0 + self.num_mma_regs_wg1 + self.num_producer_regs` 不超过 `REG_LIMIT`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L423)

<a id="rule-fed2c3932a765"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。断言要求 `self.num_mma_regs_wg0 * self.num_wg_mma + self.num_producer_regs` 不超过 `REG_LIMIT`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L440)

<a id="rule-fb1cd4b10cc0a"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。断言要求 `self.num_mma_regs_wg0 * self.num_wg_mma + self.num_producer_regs` 不超过 `REG_LIMIT`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L431)

<a id="rule-822603019a650"></a> `FlashAttentionBackwardSm90.__init__`。断言要求 `self.PdS_stage` 属于 `[1, self.Q_stage]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L99)

<a id="rule-95403580acdb6"></a> `FlashAttentionBackwardSm90.__init__`。断言要求 `self.PdS_stage` 属于 `[1, self.Q_stage]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L98)

<a id="rule-d33b0ecaea908"></a> `FlashAttentionBackwardSm90.__init__`。断言要求 `self.dO_stage` 属于 `[1, self.Q_stage]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L98)

<a id="rule-49ed442014d3b"></a> `FlashAttentionBackwardSm90.__init__`。断言要求 `self.dO_stage` 属于 `[1, self.Q_stage]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L97)

<a id="rule-d7886bb7d0d7b"></a> `FlashAttentionBackwardSm90.__init__`。分支 `dQ_single_wg`。断言要求 `self.num_wg_mma` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L142)

<a id="rule-033afcecd26c4"></a> `FlashAttentionBackwardSm90.__init__`。分支 `dQ_single_wg`。断言要求 `self.num_wg_mma` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L141)

<a id="rule-d5e9e0bf429b9"></a> `FlashAttentionBackwardSm90.__init__`。分支 `qhead_per_kvhead > 1`。断言要求 `self.num_wg_mma` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L117)

<a id="rule-fdaa74b6ad4a9"></a> `FlashAttentionBackwardSm90.__init__`。分支 `qhead_per_kvhead > 1`。断言要求 `self.num_wg_mma` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L116)

<a id="rule-bd628a21e9cfe"></a> `FlashAttentionBackwardSm90.__init__`。分支 `qhead_per_kvhead > 1`。断言要求 `self.same_hdim_kv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L116)

<a id="rule-9fe4e83c7a4d0"></a> `FlashAttentionBackwardSm90.__init__`。分支 `qhead_per_kvhead > 1`。断言要求 `self.same_hdim_kv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L115)

<a id="rule-4664a42ae4048"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `(非（const_expr(self.qhead_per_kvhead == 1)）) and (const_expr(not mdK_type == mdV_type == Float32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L198)

<a id="rule-99f9394b9143c"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `(非（const_expr(self.qhead_per_kvhead == 1)）) and (const_expr(not mdK_type == mdV_type == Float32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L197)

<a id="rule-79e545fe5c113"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L188)

<a id="rule-96b36e9a43873"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L187)

<a id="rule-f6980ca438526"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L186)

<a id="rule-b5fce202206cd"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L185)

<a id="rule-b47713b8c61cb"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mdPsum_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L190)

<a id="rule-761319c852123"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mdPsum_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L189)

<a id="rule-aba1857da480c"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mdQaccum_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L192)

<a id="rule-59b8a0c5cf339"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mdQaccum_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L191)

<a id="rule-204212628a9ea"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mdO_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L184)

<a id="rule-4f582c328c97b"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mdO_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L183)

<a id="rule-040fd4c2d118f"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 （`const_expr(self.qhead_per_kvhead == 1)`） 且 （`const_expr(not mdK_type == mdV_type == mQ_type)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L195)

<a id="rule-4c53278dc92ed"></a> `FlashAttentionBackwardSm90._check_type`。抛出 `TypeError` 的分支条件为 （`const_expr(self.qhead_per_kvhead == 1)`） 且 （`const_expr(not mdK_type == mdV_type == mQ_type)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L194)

<a id="rule-6259cddff4d5f"></a> `FlashAttentionBackwardSm90._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L199)

<a id="rule-6a5c532de48a3"></a> `FlashAttentionBackwardSm90._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L198)

<a id="rule-d92457221b0fc"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。断言要求 `self.num_wg_dQ % self.AtomLayoutMdQ` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L286)

<a id="rule-14d0eba08316d"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。断言要求 `self.num_wg_dQ % self.AtomLayoutMdQ` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L285)

<a id="rule-cd4793d0e79c2"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L157)

<a id="rule-aa16553af86f7"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L156)

<a id="rule-9f4120e91082e"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L159)

<a id="rule-0602cb5c7fb48"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L158)

<a id="rule-313d226f43043"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L161)

<a id="rule-017fd84456e41"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L160)

<a id="rule-8ef29e8dc90ce"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L165)

<a id="rule-1c67a3da7dc4d"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L164)

<a id="rule-69cc85a5630c8"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `tile_m * 2 % num_threads` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L167)

<a id="rule-f8c5b62a62581"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `tile_m * 2 % num_threads` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L166)

<a id="rule-a0e37a2368b86"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `tile_n % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L163)

<a id="rule-31e8983219087"></a> `FlashAttentionBackwardSm90.can_implement`。返回 `False` 的分支条件为 `tile_n % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L162)

<a id="rule-708ddba7c48d9"></a> `FlashAttentionBackwardSm90.dQaccum_store`。分支 `process_tile；非（const_expr(not self.use_block_sparsity)）`。断言要求 以下条件不成立（`self.deterministic`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1891)

<a id="rule-e3c7236bbe0a5"></a> `FlashAttentionBackwardSm90.dQaccum_store`。分支 `process_tile；非（const_expr(not self.use_block_sparsity)）`。断言要求 以下条件不成立（`self.deterministic`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1856)

<a id="rule-57bf3f947613b"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。分支 `非（const_expr(self.qhead_per_kvhead == 1)）；const_expr(deterministic_KV)`。断言要求 `mdK_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1703)

<a id="rule-6b7222a3a9c99"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。分支 `非（const_expr(self.qhead_per_kvhead == 1)）；const_expr(deterministic_KV)`。断言要求 `mdV_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1704)

<a id="rule-551fd72f47a61"></a> `FlashAttentionForwardSm90.__call__`。断言要求 `self.num_wg_mma` 属于 `[1, 2, 3]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L209)

<a id="rule-9457c2eaa9a8b"></a> `FlashAttentionForwardSm90.__call__`。断言要求 `self.num_wg_mma` 属于 `[1, 2, 3]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L210)

<a id="rule-09061940cb87a"></a> `FlashAttentionForwardSm90.__init__`。断言要求 `self.arch.is_family_of(Arch.sm_90a)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L70)

<a id="rule-6210c8ac7bd9a"></a> `FlashAttentionForwardSm90.__init__`。断言要求 （`self.arch` 至少为 `Arch.sm_90`） 且 （`self.arch` 不超过 `Arch.sm_90a`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L69)

<a id="rule-a96f464e8624c"></a> `FlashAttentionForwardSm90.__init__`。断言要求 （`self.use_tma_KV`） 或 （以下条件不成立（（`self.check_hdim_oob`） 或 （`self.check_hdim_v_oob`）））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L65)

<a id="rule-cf5df318525fe"></a> `FlashAttentionForwardSm90.__init__`。断言要求 （`self.use_tma_KV`） 或 （以下条件不成立（（`self.check_hdim_oob`） 或 （`self.check_hdim_v_oob`）））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L66)

<a id="rule-1eea2c3272809"></a> `FlashAttentionForwardSm90.warp_scheduler_barrier_arrive`。分支 `const_expr(self.use_scheduler_barrier)`。断言要求 `self.num_wg_mma` 属于 `[2, 3]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L1524)

<a id="rule-be8039479acaa"></a> `FlashAttentionForwardSm90.warp_scheduler_barrier_arrive`。分支 `const_expr(self.use_scheduler_barrier)`。断言要求 `self.num_wg_mma` 属于 `[2, 3]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1535)

<a id="rule-3f758dd4571fd"></a> `GemmSm90.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.a_dtype.width != 16 and self.a_dtype.width != 8)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L416)

<a id="rule-b0441d61de6a1"></a> `GemmSm90.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.a_dtype.width != self.b_dtype.width)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L414)

<a id="rule-b1d715023bc5d"></a> `GemmSm90.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.a_dtype.width == 16 and self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L412)

<a id="rule-28fc2e80a24e9"></a> `GemmSm90.__call__`。断言要求 `varlen_args.mAIdx is not None` 等于 `self.gather_A`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L420)

<a id="rule-02ff8b5d65553"></a> `GemmSm90.__init__`。抛出 `ValueError` 的分支条件为 `(not self.pingpong) and (非（tile_M in [192, 320]）) and (not (tile_N % 16 == 0 and tile_N <= 256 or (tile_N % 32 == 0 and tile_N <= 512)))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L177)

<a id="rule-c572717a704ba"></a> `GemmSm90.__init__`。抛出 `ValueError` 的分支条件为 `(非（not self.pingpong）) and (not (tile_N % 16 == 0 and tile_N <= tile_N_max))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L185)

<a id="rule-fcf3e5aff676e"></a> `GemmSm90.__init__`。抛出 `ValueError` 的分支条件为 `(非（not self.pingpong）) and (tile_M not in [64, 128, 192])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L182)

<a id="rule-70f3b50f229ed"></a> `GemmSm90.__init__`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`self.pingpong`）） 且 （`tile_M` 不属于 `[64, 128, 192, 256, 320]`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L166)

<a id="rule-095efb06929d5"></a> `GemmSm90.__init__`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`self.pingpong`）） 且 （`tile_M` 属于 `[192, 320]`） 且 （以下条件不成立（（`tile_N % 32` 等于 `0`） 且 （`tile_N` 不超过 `tile_N_max`）））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L170)

<a id="rule-c1deed8f9b2c3"></a> `GemmSm90.__init__`。断言要求 `len(tile_shape_mnk)` 属于 `[2, 3]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L157)

<a id="rule-34b67f961199b"></a> `GemmSm90.__init__`。断言要求 `self.mma_warp_groups` 属于 `[1, 2, 3]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L216)

[返回SM90 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-907c823e8)
