# cute.local_tile · 调用时的参数与作用域（3）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8ca25a95457251"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mQ[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(block_m, prefetch_d_qk)`。 [_dq_generic_sm80.py 第 407 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L407)

<a id="args-9ab513c0fce4c5"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mQ[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(block_m, s)`。 [_dq_generic_sm80.py 第 382 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L382)

<a id="args-7730d2f1b54850"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mV[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, prefetch_d_dov)`。 [_dq_generic_sm80.py 第 480 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L480)

<a id="args-22ade059a2854b"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mV[batch_idx, None, kv_head_idx, None]`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(n_block, s)`。 [_dq_generic_sm80.py 第 455 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L455)

<a id="args-f04fc98f3624ce"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mdO[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(block_m, prefetch_d_dov)`。 [_dq_generic_sm80.py 第 475 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L475)

<a id="args-cf3f9dfb0acafb"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：原 tensor为 `mdO[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(block_m, s)`。 [_dq_generic_sm80.py 第 450 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L450)

<a id="args-6a60a643866c53"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：原 tensor为 `mdQ[batch_idx, None, q_head_idx, None]`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(m_block, d_block)`。 [_dq_generic_sm80.py 第 752 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L752)

<a id="args-2d628fc431cc78"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`：原 tensor为 `mdQ_cur`，tile为 `(self.tile_m, self.dQ_n_half)`，tile 坐标为 `(m_block, half_tile_idx)`。 [_dq_d512_sm90.py 第 1794 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1794)

<a id="args-34bbc7e1e83b68"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dq_d512_sm90.py 第 859 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L859)

<a id="args-d75c2e1811ccfd"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mKt_half_cur`，tile为 `(self.tile_n, self.dQ_n_half)`，tile 坐标为 `(None, half_idx_back)`。 [_dq_d512_sm90.py 第 947 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L947)

<a id="args-41316fe8c040fc"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mKt_half_cur`，tile为 `(self.tile_n, self.dQ_n_half)`，tile 坐标为 `(None, half_idx_front)`。 [_dq_d512_sm90.py 第 942 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L942)

<a id="args-844552f07913b3"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dq_d512_sm90.py 第 807 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L807)

<a id="args-ca88d46a08d973"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dq_d512_sm90.py 第 827 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L827)

<a id="args-22db49278a19b7"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dq_d512_sm90.py 第 914 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L914)

<a id="args-ab00c32c3835e7"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mdO_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, d_inner)`。 [_dq_d512_sm90.py 第 882 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L882)

<a id="args-cde59f392c23de"></a> `FFPAAttnBwdDQSm90SplitD.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dq_d512_sm90.py 第 808 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L808)

<a id="args-1c22e92102f7f1"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：原 tensor为 `mdQ_cur`，tile为 `(self.tile_m, self.dQ_n_half)`，tile 坐标为 `(m_block, 2)`。 [_dq_d384_sm90.py 第 2060 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2060)

<a id="args-bb7b847beb9725"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：原 tensor为 `mdQ_cur`，tile为 `(self.tile_m, self.dQ_n_half)`，tile 坐标为 `(m_block, half_tile_idx)`。 [_dq_d384_sm90.py 第 2025 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2025)

<a id="args-90c7f131c90944"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dq_d384_sm90.py 第 977 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L977)

<a id="args-c60a5e9e7ddbf5"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mK_tail_cur`，tile为 `(self.tile_n, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dq_d384_sm90.py 第 1018 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1018)

<a id="args-1e5478c376cdd2"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mKt_half_cur`，tile为 `(self.tile_n, self.dQ_n_half)`，tile 坐标为 `(None, 0)`。 [_dq_d384_sm90.py 第 1110 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1110)

<a id="args-f76a2ca4bb3a7b"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mKt_half_cur`，tile为 `(self.tile_n, self.dQ_n_half)`，tile 坐标为 `(None, 1)`。 [_dq_d384_sm90.py 第 1113 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1113)

<a id="args-48f242deb23ce9"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mKt_half_cur`，tile为 `(self.tile_n, self.dQ_n_half)`，tile 坐标为 `(None, 2)`。 [_dq_d384_sm90.py 第 1139 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1139)

<a id="args-e86d9562aba6ce"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dq_d384_sm90.py 第 941 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L941)

<a id="args-6fe03ec735d5d7"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dq_d384_sm90.py 第 958 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L958)

<a id="args-35d830e64ca459"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mQ_tail_cur`，tile为 `(self.tile_m, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dq_d384_sm90.py 第 995 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L995)

<a id="args-44a4e0ba4e9e55"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dq_d384_sm90.py 第 1053 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1053)

<a id="args-f450c9ada0e799"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mV_tail_cur`，tile为 `(self.tile_n, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dq_d384_sm90.py 第 1094 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1094)

<a id="args-e6f5c8ea6da2a3"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mdO_cur`，tile为 `(self.tile_m, self.d_chunk)`，tile 坐标为 `(None, 0)`。 [_dq_d384_sm90.py 第 1034 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1034)

<a id="args-fa6b30299a8535"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mdO_tail_cur`，tile为 `(self.tile_m, self.d_chunk_tail)`，tile 坐标为 `(None, 2)`。 [_dq_d384_sm90.py 第 1071 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1071)

<a id="args-e12c3d3f9b6592"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [_dq_d384_sm90.py 第 942 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L942)

<a id="args-e2354dc873a2ae"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_bwd_preprocess.py 第 272 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L272)

<a id="args-2a02c75bb1b37d"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mLSElog2_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_bwd_preprocess.py 第 361 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L361)

<a id="args-a86ca3a8b104d5"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mO_cur`，tile为 `blk_shape`，tile 坐标为 `(m_block, 0)`。 [_bwd_preprocess.py 第 278 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L278)

<a id="args-9ff7d694741228"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mPdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_bwd_preprocess.py 第 328 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L328)

<a id="args-f0e61dccb78db8"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mdLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_bwd_preprocess.py 第 325 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L325)

<a id="args-1a347be99998b4"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mdO_cur`，tile为 `blk_shape`，tile 坐标为 `(m_block, 0)`。 [_bwd_preprocess.py 第 279 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L279)

<a id="args-25091e453c953d"></a> `FFPAAttnBwdPreprocess.kernel`：原 tensor为 `mdQaccum_cur`，tile为 `blkdQaccum_shape`，tile 坐标为 `(m_block,)`。 [_bwd_preprocess.py 第 350 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L350)

<a id="args-4ea714c3a6c1bf"></a> `FFPAAttnFwdSm80SplitD.kernel`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(n_block, d_group + 1)`。 [_fwd_generic_sm80.py 第 550 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L550)

<a id="args-80395640fe88d5"></a> `FFPAAttnFwdSm80SplitD.kernel`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(n_block, d_group)`。 [_fwd_generic_sm80.py 第 533 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L533)

<a id="args-150156490ec739"></a> `FFPAAttnFwdSm80SplitD.kernel`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(m_block, d_group + 1)`。 [_fwd_generic_sm80.py 第 573 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L573)

<a id="args-a99f288f4d51e4"></a> `FFPAAttnFwdSm80SplitD.kernel`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(m_block, d_group)`。 [_fwd_generic_sm80.py 第 530 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L530)

<a id="args-109af4e9f960d1"></a> `FFPAAttnFwdSm80SplitD.kernel`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block, v_group + 1)`。 [_fwd_generic_sm80.py 第 620 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L620)

<a id="args-4d7f2035f5f063"></a> `FFPAAttnFwdSm80SplitD.kernel`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block, v_group)`。 [_fwd_generic_sm80.py 第 601 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L601)

<a id="args-dd3d70e7fdb4a3"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_fwd_generic_sm80.py 第 933 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L933)

<a id="args-694357a4561cb6"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：原 tensor为 `mO_cur`，tile为 `(self.tile_m, self.tile_hdimv)`，tile 坐标为 `(m_block, v_group)`。 [_fwd_generic_sm80.py 第 966 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L966)

<a id="args-6cfbd722aa8f8c"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_fwd_d512_sm90.py 第 1794 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1794)

<a id="args-2fa29aef766b57"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：原 tensor为 `mO_cur`，tile为 `(self.tile_m, self.tile_hdimv_half)`，tile 坐标为 `(m_block, wg_idx)`。 [_fwd_d512_sm90.py 第 1776 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1776)

<a id="args-5e1f523b89aa85"></a> `FFPAAttnFwdSm90SplitD.producer`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim_full)`，tile 坐标为 `(None, 0)`。 [_fwd_d512_sm90.py 第 922 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L922)

<a id="args-6a8673105372d3"></a> `FFPAAttnFwdSm90SplitD.producer`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.tile_hdim_full)`，tile 坐标为 `(None, 0)`。 [_fwd_d512_sm90.py 第 898 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L898)

<a id="args-f923760befffc7"></a> `FFPAAttnFwdSm90SplitD.producer`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(None, 0)`。 [_fwd_d512_sm90.py 第 942 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L942)

<a id="args-e607de71168ac9"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(n_block, d_group + 1)`。 [_fwd_generic_sm80.py 第 1445 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1445)

<a id="args-bec4b64f199f66"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(n_block, d_group)`。 [_fwd_generic_sm80.py 第 1431 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1431)

<a id="args-87b8b416ba07f6"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.head_dim)`，tile 坐标为 `(m_block, 0)`。 [_fwd_generic_sm80.py 第 1410 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1410)

<a id="args-e71473c88be834"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block, v_group + 1)`。 [_fwd_generic_sm80.py 第 1507 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1507)

<a id="args-14c14f69addc9d"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block, v_group)`。 [_fwd_generic_sm80.py 第 1488 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1488)

<a id="args-c1e365359280c3"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `sQ_full`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(0, 0)`。 [_fwd_generic_sm80.py 第 1372 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1372)

<a id="args-1afc9a0ab8c344"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：原 tensor为 `sQ_full`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(0, d_group)`。 [_fwd_generic_sm80.py 第 1456 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1456)

<a id="args-3f181e4930abfe"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [_fwd_generic_sm80.py 第 1804 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1804)

<a id="args-855dffe5f9a488"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：原 tensor为 `mO_cur`，tile为 `(self.tile_m, self.tile_hdimv)`，tile 坐标为 `(m_block, v_group)`。 [_fwd_generic_sm80.py 第 1837 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1837)

<a id="args-5e57b5a1ffb286"></a> `FlashAttentionBackwardPostprocess.kernel`：原 tensor为 `gdQaccum`，tile为 `(self.tile_m * self.dQ_reduce_ncol,)`，tile 坐标为 `(stage_idx,)`。 [flash_bwd_postprocess.py 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L437)

<a id="args-d7682579982432"></a> `FlashAttentionBackwardPostprocess.kernel`：原 tensor为 `mdQ_cur`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(m_block, 0)`。 [flash_bwd_postprocess.py 第 371 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L371)

<a id="args-59d33c0accbe4c"></a> `FlashAttentionBackwardPostprocess.kernel`：原 tensor为 `mdQaccum_cur`，tile为 `(self.tile_m * self.tile_hdim,)`，tile 坐标为 `(m_block,)`。 [flash_bwd_postprocess.py 第 370 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L370)

<a id="args-3c518ade3bf173"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [flash_bwd_preprocess.py 第 350 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L350)

<a id="args-56d61787af148e"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mLSElog2_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [flash_bwd_preprocess.py 第 439 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L439)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
