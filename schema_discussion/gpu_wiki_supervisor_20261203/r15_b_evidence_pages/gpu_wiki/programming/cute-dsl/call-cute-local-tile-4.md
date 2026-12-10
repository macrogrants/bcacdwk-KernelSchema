# cute.local_tile · 调用时的参数与作用域（4）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b6b31d8c564917"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mO_cur`，tile为 `blk_shape`，tile 坐标为 `(m_block, 0)`。 [flash_bwd_preprocess.py 第 356 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L356)

<a id="args-c33f6d33d075c9"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mPdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [flash_bwd_preprocess.py 第 404 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L404)

<a id="args-238760d1eb90bb"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mX`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block, None)`。 [flash_bwd_preprocess.py 第 453 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L453)

<a id="args-004df7cca9be66"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mdLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [flash_bwd_preprocess.py 第 401 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L401)

<a id="args-b28bb6d2c66cb7"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mdO_cur`，tile为 `blk_shape`，tile 坐标为 `(m_block, 0)`。 [flash_bwd_preprocess.py 第 357 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L357)

<a id="args-061fb296aeaceb"></a> `FlashAttentionBackwardPreprocess.kernel`：原 tensor为 `mdQaccum_cur`，tile为 `blkdQaccum_shape`，tile 坐标为 `(m_block,)`。 [flash_bwd_preprocess.py 第 426 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L426)

<a id="args-6351841d926795"></a> `FlashAttentionBackwardSm100.compute_loop`：原 tensor为 `mdK_cur`，tile为 `(cluster_tile_n, self.tile_hdim)`，tile 坐标为 `(n_block_for_tile, 0)`。 [flash_bwd_sm100.py 第 3397 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3397)

<a id="args-b8188d3e2dc9b7"></a> `FlashAttentionBackwardSm100.compute_loop`：原 tensor为 `mdV_cur`，tile为 `(cluster_tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block_for_tile, 0)`。 [flash_bwd_sm100.py 第 3400 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3400)

<a id="args-0de968b480cda6"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：原 tensor为 `mdQaccum_cur`，tile为 `(self.tile_m * self.tile_hdim,)`，tile 坐标为 `(None,)`。 [flash_bwd_sm100.py 第 3522 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3522)

<a id="args-ca4224937157b1"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：原 tensor为 `mdK_cur`，tile为 `(self.mma_tiler_dsq[0], self.tile_hdim)`，tile 坐标为 `(None, 0)`。 [flash_bwd_sm100.py 第 3837 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3837)

<a id="args-cda6bc21713bf6"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：原 tensor为 `mdV_cur`，tile为 `(self.mma_tiler_pdo[0], self.tile_hdimv)`，tile 坐标为 `(None, 0)`。 [flash_bwd_sm100.py 第 3783 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3783)

<a id="args-c7b9fc9a27f1db"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：原 tensor为 `gdKV`，tile为 `epi_tile`，tile 坐标为 `(0, None)`。 [flash_bwd_sm100.py 第 3903 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3903)

<a id="args-62ab125d394a63"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：原 tensor为 `mdKV_cur`，tile为 `(self.tile_n * tile_hdim,)`，tile 坐标为 `(n_block,)`。 [flash_bwd_sm100.py 第 3914 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3914)

<a id="args-6b672dfc7dc13f"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：原 tensor为 `mdKV_cur`，tile为 `(self.tile_n, tile_hdim)`，tile 坐标为 `(n_block, 0)`。 [flash_bwd_sm100.py 第 3899 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3899)

<a id="args-8a5e4bbffdb906"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mK_cur`，tile为 `cute.select(self.mma_tiler_kq, mode=[0, 2])`，tile 坐标为 `(n_block_cta_group, 0)`。 [flash_bwd_sm100.py 第 1789 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1789)

<a id="args-56d30d7e003454"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mKt_cur`，tile为 `cute.select(self.mma_tiler_dsk, mode=[1, 2])`，tile 坐标为 `(0, n_block_cta_group)`。 [flash_bwd_sm100.py 第 1883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1883)

<a id="args-f2e7b161742c69"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [flash_bwd_sm100.py 第 1796 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1796)

<a id="args-6741adb2195eef"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mQ_cur`，tile为 `cute.select(self.mma_tiler_kq, mode=[1, 2])`，tile 坐标为 `(None, 0)`。 [flash_bwd_sm100.py 第 1794 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1794)

<a id="args-29cd0848b1bf3c"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mQt_cur`，tile为 `cute.select(self.mma_tiler_dsq, mode=[1, 2])`，tile 坐标为 `(0, None)`。 [flash_bwd_sm100.py 第 1867 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1867)

<a id="args-53dad9fa4529dc"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mV_cur`，tile为 `cute.select(self.mma_tiler_vdo, mode=[0, 2])`，tile 坐标为 `(n_block_cta_group, 0)`。 [flash_bwd_sm100.py 第 1823 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1823)

<a id="args-2cf67fedfa3f17"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mdO_cur`，tile为 `cute.select(self.mma_tiler_pdo, mode=[1, 2])`，tile 坐标为 `(0, None)`。 [flash_bwd_sm100.py 第 1798 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1798)

<a id="args-c4af38f33a7dd8"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mdOt_cur`，tile为 `cute.select(self.mma_tiler_vdo, mode=[1, 2])`，tile 坐标为 `(None, 0)`。 [flash_bwd_sm100.py 第 1838 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1838)

<a id="args-08abb64105ee73"></a> `FlashAttentionBackwardSm100.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [flash_bwd_sm100.py 第 1797 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1797)

<a id="args-1cc54f0b1ad797"></a> `FlashAttentionBackwardSm80.epilogue`：原 tensor为 `mdK_cur`，tile为 `(self.n_block_size * self.head_dim_padded,)`，tile 坐标为 `(n_block,)`。 [flash_bwd.py 第 1166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1166)

<a id="args-d3a4574e57a936"></a> `FlashAttentionBackwardSm80.epilogue`：原 tensor为 `mdK_cur`，tile为 `blkdK_shape`，tile 坐标为 `(n_block, 0)`。 [flash_bwd.py 第 1104 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1104)

<a id="args-ea89174d42b0b3"></a> `FlashAttentionBackwardSm80.epilogue`：原 tensor为 `mdV_cur`，tile为 `(self.n_block_size * self.head_dim_v_padded,)`，tile 坐标为 `(n_block,)`。 [flash_bwd.py 第 1165 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1165)

<a id="args-cbe1c198ba4af7"></a> `FlashAttentionBackwardSm80.epilogue`：原 tensor为 `mdV_cur`，tile为 `blkdV_shape`，tile 坐标为 `(n_block, 0)`。 [flash_bwd.py 第 1105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1105)

<a id="args-04f6bfaea25b24"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mK_cur`，tile为 `blkK_shape`，tile 坐标为 `(n_block, 0)`。 [flash_bwd.py 第 583 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L583)

<a id="args-f28942f8d720c4"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mLSE_cur`，tile为 `(self.m_block_size,)`，tile 坐标为 `(None,)`。 [flash_bwd.py 第 588 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L588)

<a id="args-1ca47e64d59beb"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mQ_cur`，tile为 `blkQ_shape`，tile 坐标为 `(None, 0)`。 [flash_bwd.py 第 581 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L581)

<a id="args-e415b68c91f8a5"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mV_cur`，tile为 `blkV_shape`，tile 坐标为 `(n_block, 0)`。 [flash_bwd.py 第 585 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L585)

<a id="args-5fb33337757e66"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mdO_cur`，tile为 `blkdO_shape`，tile 坐标为 `(None, 0)`。 [flash_bwd.py 第 587 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L587)

<a id="args-def3eebb4017d4"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mdPsum_cur`，tile为 `(self.m_block_size,)`，tile 坐标为 `(None,)`。 [flash_bwd.py 第 589 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L589)

<a id="args-7a3a6075f69e9f"></a> `FlashAttentionBackwardSm80.kernel`：原 tensor为 `mdQaccum_cur`，tile为 `(self.m_block_size * self.head_dim_padded,)`，tile 坐标为 `(None,)`。 [flash_bwd.py 第 590 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L590)

<a id="args-6a12def02904d2"></a> `FlashAttentionBackwardSm90.dQaccum_store`：原 tensor为 `mdQaccum_cur`，tile为 `(cute.make_layout((self.tile_m * self.tile_hdim // self.num_wg_dQ, self.num_wg_dQ)),)`，tile 坐标为 `(None,)`。 [flash_bwd_sm90.py 第 1800 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1800)

<a id="args-e0b2e628f0214a"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：原 tensor为 `mdK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(n_block, 0)`。 [flash_bwd_sm90.py 第 1655 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1655)

<a id="args-7bb8d881ec1028"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：原 tensor为 `mdKaccum_cur`，tile为 `(self.tile_n * self.tile_hdim,)`，tile 坐标为 `(n_block,)`。 [flash_bwd_sm90.py 第 1714 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1714)

<a id="args-48fddd04b121a0"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：原 tensor为 `mdV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block, 0)`。 [flash_bwd_sm90.py 第 1656 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1656)

<a id="args-05ae1b6d04b48c"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：原 tensor为 `mdVaccum_cur`，tile为 `(self.tile_n * self.tile_hdimv,)`，tile 坐标为 `(n_block,)`。 [flash_bwd_sm90.py 第 1716 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1716)

<a id="args-c28fe58b1481b5"></a> `FlashAttentionBackwardSm90.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(n_block, 0)`。 [flash_bwd_sm90.py 第 895 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L895)

<a id="args-6169ff7e7efbee"></a> `FlashAttentionBackwardSm90.load`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [flash_bwd_sm90.py 第 908 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L908)

<a id="args-171d62bb4196f6"></a> `FlashAttentionBackwardSm90.load`：原 tensor为 `mQ_cur`，tile为 `(self.tile_m, self.tile_hdim)`，tile 坐标为 `(None, 0)`。 [flash_bwd_sm90.py 第 906 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L906)

<a id="args-9a2f84cf40c672"></a> `FlashAttentionBackwardSm90.load`：原 tensor为 `mV_cur`，tile为 `(self.tile_n, self.tile_hdimv)`，tile 坐标为 `(n_block, 0)`。 [flash_bwd_sm90.py 第 896 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L896)

<a id="args-f8548a65c401cb"></a> `FlashAttentionBackwardSm90.load`：原 tensor为 `mdO_cur`，tile为 `(self.tile_m, self.tile_hdimv)`，tile 坐标为 `(None, 0)`。 [flash_bwd_sm90.py 第 907 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L907)

<a id="args-21f37b69b42077"></a> `FlashAttentionBackwardSm90.load`：原 tensor为 `mdPsum_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(None,)`。 [flash_bwd_sm90.py 第 909 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L909)

<a id="args-829d72e4ddfa45"></a> `FlashAttentionForwardBase.epilogue`：原 tensor为 `mLSE_cur`，tile为 `(self.tile_m,)`，tile 坐标为 `(m_block,)`。 [flash_fwd.py 第 371 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L371)

<a id="args-65e0d709c9a51c"></a> `FlashAttentionForwardBase.epilogue`：原 tensor为 `mO_cur`，tile为 `(self.tile_m, self.tile_hdimv)`，tile 坐标为 `(m_block, 0)`。 [flash_fwd.py 第 405 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L405)

<a id="args-39d81f5dcf5503"></a> `FlashAttentionForwardSm100.correction_loop`：原 tensor为 `mLSE_cur`，tile为 `(self.m_block_size,)`，tile 坐标为 `(m_tile_idx,)`。 [flash_fwd_sm100.py 第 2786 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2786)

<a id="args-66dc99aa032483"></a> `FlashAttentionForwardSm100.correction_loop`：原 tensor为 `mO_cur`，tile为 `tiler_gO`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm100.py 第 2559 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2559)

<a id="args-ec77e459de5ac9"></a> `FlashAttentionForwardSm100.epilogue_s2g`：原 tensor为 `mO_cur`，tile为 `tiler_gO`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm100.py 第 3075 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3075)

<a id="args-5e7ef4de03c753"></a> `FlashAttentionForwardSm100.load`：原 tensor为 `mK_cur`，tile为 `cute.select(self.mma_tiler_qk, mode=[1, 2])`，tile 坐标为 `(None, 0)`。 [flash_fwd_sm100.py 第 1403 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1403)

<a id="args-ec23edf7584c39"></a> `FlashAttentionForwardSm100.load`：原 tensor为 `mK_cur`，tile为 `cute.select(self.mma_tiler_qk, mode=[1, 2])`，tile 坐标为 `(None, 0, None)`。 [flash_fwd_sm100.py 第 1412 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1412)

<a id="args-0e48dea01568a4"></a> `FlashAttentionForwardSm100.load`：原 tensor为 `mQ_cur`，tile为 `tiler_gQ`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm100.py 第 1381 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1381)

<a id="args-6f4cbfad4ba18c"></a> `FlashAttentionForwardSm100.load`：原 tensor为 `mV_cur`，tile为 `cute.select(self.mma_tiler_pv, mode=[1, 2])`，tile 坐标为 `(0, None)`。 [flash_fwd_sm100.py 第 1406 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1406)

<a id="args-b6e1fb1b18a601"></a> `FlashAttentionForwardSm100.load`：原 tensor为 `mV_cur`，tile为 `cute.select(self.mma_tiler_pv, mode=[1, 2])`，tile 坐标为 `(0, None, None)`。 [flash_fwd_sm100.py 第 1415 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1415)

<a id="args-e3f5f600db5238"></a> `FlashAttentionForwardSm100Simple.correction_loop`：原 tensor为 `mLSE_cur`，tile为 `(self.m_block_size,)`，tile 坐标为 `(m_tile_idx,)`。 [flash_fwd_sm100_trace.py 第 2123 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2123)

<a id="args-f64e173f7dde53"></a> `FlashAttentionForwardSm100Simple.correction_loop`：原 tensor为 `mO_cur`，tile为 `tiler_gO`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm100_trace.py 第 1995 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1995)

<a id="args-f4912102d8ec2f"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`：原 tensor为 `mO_cur`，tile为 `tiler_gO`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm100_trace.py 第 2380 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2380)

<a id="args-40ea25990ef167"></a> `FlashAttentionForwardSm100Simple.load`：原 tensor为 `mK_cur`，tile为 `cute.select(self.mma_tiler_qk, mode=[1, 2])`，tile 坐标为 `(None, 0)`。 [flash_fwd_sm100_trace.py 第 1080 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1080)

<a id="args-3c1a58c58ce8b6"></a> `FlashAttentionForwardSm100Simple.load`：原 tensor为 `mQ_cur`，tile为 `tiler_gQ`，tile 坐标为 `(m_block, 0)`。 [flash_fwd_sm100_trace.py 第 1071 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1071)

<a id="args-69ca21152b39c9"></a> `FlashAttentionForwardSm100Simple.load`：原 tensor为 `mV_cur`，tile为 `cute.select(self.mma_tiler_pv, mode=[1, 2])`，tile 坐标为 `(0, None)`。 [flash_fwd_sm100_trace.py 第 1083 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1083)

<a id="args-38ffb5edfd91d8"></a> `FlashAttentionForwardSm80.kernel`：原 tensor为 `mK_cur`，tile为 `blkK_shape`，tile 坐标为 `(None, 0)`。 [flash_fwd.py 第 829 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L829)

<a id="args-203981ccb0ce75"></a> `FlashAttentionForwardSm80.kernel`：原 tensor为 `mQ_cur`，tile为 `blkQ_shape`，tile 坐标为 `(m_block, 0)`。 [flash_fwd.py 第 828 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L828)

<a id="args-003f36a3d49980"></a> `FlashAttentionForwardSm80.kernel`：原 tensor为 `mV_cur`，tile为 `blkV_shape`，tile 坐标为 `(None, 0)`。 [flash_fwd.py 第 830 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L830)

<a id="args-9dc3f95a8c788e"></a> `FlashAttentionForwardSm90.load`：原 tensor为 `mK_cur`，tile为 `(self.tile_n, self.tile_hdim)`，tile 坐标为 `(0, 0, None)`。 [flash_fwd_sm90.py 第 701 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L701)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
