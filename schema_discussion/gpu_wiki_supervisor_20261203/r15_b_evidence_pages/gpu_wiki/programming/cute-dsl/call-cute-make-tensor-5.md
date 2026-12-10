# cute.make_tensor · 调用时的参数与作用域（5）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4621a6570180d1"></a> `CorrectionRole.run`：`tStS.iterator + self.tmem_vec0_offset`，`tStS_vec_layout`。 [correction.py 第 304 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L304)

<a id="args-87e3b93aa35f1e"></a> `CorrectionRole.run`：`tStS.iterator + self.tmem_vec1_offset`，`tStS_vec_layout`。 [correction.py 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L307)

<a id="args-342a2937668609"></a> `CpasyncGatherKVManager.load_X`：`mX_cur_copy_ki.iterator`，`tXsX_k.layout`。 [topk_gather_kv.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L272)

<a id="args-df479204561835"></a> `CpasyncGatherKVManager.load_X`：`x_gmem_ptr`，`cute.make_layout((head_dim,))`。 [topk_gather_kv.py 第 265 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L265)

<a id="args-a8d13622a585e8"></a> `DenseGemmKernel.__call__`：`sfa.iterator`，`self.sfa_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L413)

<a id="args-eb545d4d1037cb"></a> `DenseGemmKernel.__call__`：`sfb.iterator`，`self.sfb_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L418)

<a id="args-e7bd433ccea726"></a> `DenseGemmKernel._partition_fragment_SFA`：`sfa_tensor.iterator`，`thrfrg_sfa_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L544)

<a id="args-366316d1a6daaf"></a> `DenseGemmKernel._partition_fragment_SFB`：`sfb_tensor.iterator`，`thrfrg_sfb_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 558 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L558)

<a id="args-bce3020592b782"></a> `DenseGemmKernel.kernel`：`tmem_ptr`，`tCtAcc_fake.layout`。 [dense_gemm.py 第 702 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L702)

<a id="args-6ef45418fcbb5a"></a> `DenseGemmKernel.wrapper`：`a_ptr`，`layout=cute.make_ordered_layout((m, k, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2458)

<a id="args-2c1a46b5af85ce"></a> `DenseGemmKernel.wrapper`：`a_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, sf_m, 4, sf_k, l), order=(2, 1, 4, 0, 3, 5))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2472)

<a id="args-a365a83da0a59f"></a> `DenseGemmKernel.wrapper`：`b_ptr`，`layout=cute.make_ordered_layout((n, k, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2462)

<a id="args-8bae9c203bc411"></a> `DenseGemmKernel.wrapper`：`b_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, sf_n, 4, sf_k, l), order=(2, 1, 4, 0, 3, 5))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2479)

<a id="args-ec13c32b721f69"></a> `DenseGemmKernel.wrapper`：`mC.iterator`，`layout=cute.make_ordered_layout((m, n, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2468)

<a id="args-ac0396b31c9c59"></a> `FFPAAttnFwdSm80SplitD.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=lse_transpose)`。 [_fwd_generic_sm80.py 第 339 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L339)

<a id="args-ebed23cc73df6f"></a> `FFPAAttnFwdSm80SplitD.__call__`：`t.iterator`，`cute.select(t.layout, mode=kv_transpose)`。 [_fwd_generic_sm80.py 第 334 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L334)

<a id="args-143c2f572f679e"></a> `FFPAAttnFwdSm80SplitD.__call__`：`t.iterator`，`cute.select(t.layout, mode=qo_transpose)`。 [_fwd_generic_sm80.py 第 330 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L330)

<a id="args-bab48535c3efd9"></a> `FFPAAttnFwdSm80SplitD.kernel`：`cute.recast_ptr(sQ.iterator, dtype=self.dtype)`，`sV_layout`。 [_fwd_generic_sm80.py 第 473 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L473)

<a id="args-ff4a98d30ef144"></a> `FFPAAttnFwdSm80SplitD.kernel`：`sQ.iterator`，`sO_layout`。 [_fwd_generic_sm80.py 第 770 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L770)

<a id="args-f2b66a2fec7a7b"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`gLSE.iterator`，`gLSE_expanded_layout`。 [_fwd_generic_sm80.py 第 937 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L937)

<a id="args-50e0b95ab1d372"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`gLSE.iterator`，`gLSE_expanded_layout`。 [_fwd_d512_sm90.py 第 1798 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1798)

<a id="args-f8cb47e582333f"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=lse_transpose)`。 [_fwd_generic_sm80.py 第 1232 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1232)

<a id="args-d37d83b56bca81"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`t.iterator`，`cute.select(t.layout, mode=kv_transpose)`。 [_fwd_generic_sm80.py 第 1227 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1227)

<a id="args-7d82c96e77e67e"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`t.iterator`，`cute.select(t.layout, mode=qo_transpose)`。 [_fwd_generic_sm80.py 第 1223 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1223)

<a id="args-72d3c4e7d27fa0"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`gLSE.iterator`，`gLSE_expanded_layout`。 [_fwd_generic_sm80.py 第 1808 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1808)

<a id="args-b53beb9ae8087a"></a> `FlashAttentionBackwardPostprocess.kernel`：`acc.iterator`，`cute.make_layout(tdQsdQaccum.shape)`。 [flash_bwd_postprocess.py 第 528 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L528)

<a id="args-ab0d8877a6381d"></a> `FlashAttentionBackwardPostprocess.kernel`：`cute.recast_ptr(sdQaccum.iterator, dtype=self.dtype)`，`sdQ_layout`。 [flash_bwd_postprocess.py 第 314 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L314)

<a id="args-cf779ae42742b1"></a> `FlashAttentionBackwardPostprocess.kernel`：`cute.recast_ptr(sdQaccum.iterator, sdQ_layout.inner, dtype=self.dtype)`，`sdQ_layout.outer`。 [flash_bwd_postprocess.py 第 317 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L317)

<a id="args-bf5d58b068a46e"></a> `FlashAttentionBackwardPostprocess.kernel`：`cute.recast_ptr(tdQrdQ_r2s_cpy.iterator)`，`tdQrdQ_r2s[(None, 0), (stage_lo, stage_hi), 0, 0].shape`。 [flash_bwd_postprocess.py 第 474 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L474)

<a id="args-ee7a6a1e6a68e7"></a> `FlashAttentionBackwardPostprocess.kernel`：`gdQaccum_stage.iterator`，`gdQaccum_layout_g2s`。 [flash_bwd_postprocess.py 第 442 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L442)

<a id="args-25530d22d2d19a"></a> `FlashAttentionBackwardPostprocess.kernel`：`mdQaccum_cur_ptr`，`mdQaccum_cur.layout`。 [flash_bwd_postprocess.py 第 368 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L368)

<a id="args-72c671a53139c0"></a> `FlashAttentionBackwardPostprocess.kernel`：`rdQ.iterator`，`taccdQcdQ_shape`。 [flash_bwd_postprocess.py 第 562 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L562)

<a id="args-0469111049958f"></a> `FlashAttentionBackwardPostprocess.kernel`：`sdQaccum.iterator`，`cute.make_layout(cute.size(sdQaccum))`。 [flash_bwd_postprocess.py 第 312 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L312)

<a id="args-2df34c695466ba"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQcdQ.iterator`，`tdQcdQ.layout`。 [flash_bwd_postprocess.py 第 392 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L392)

<a id="args-a0a29811f6b8b8"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ_fp32.iterator`，`tdQrdQ_fp32.shape`。 [flash_bwd_postprocess.py 第 400 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L400)

<a id="args-5270f0026baf74"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ_s2r_cpy.iterator`，`cute.make_layout(sdQaccum_src.shape)`。 [flash_bwd_postprocess.py 第 464 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L464)

<a id="args-dfffc4ba115186"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQtdQ.iterator`，`tdQtdQ.layout`。 [flash_bwd_postprocess.py 第 382 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L382)

<a id="args-2091968e57211d"></a> `FlashAttentionBackwardPreprocess.__call__`：`mX.iterator`，`cute.select(mX.layout, mode=QO_layout_transpose)`。 [flash_bwd_preprocess.py 第 191 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L191)

<a id="args-68dbbc12755751"></a> `FlashAttentionBackwardSm100.compute_loop`：`cute.recast_ptr(sdS_xchg.iterator, sdS_epi_layout.inner)`，`sdS_layout`。 [flash_bwd_sm100.py 第 2945 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2945)

<a id="args-3e19ba80333f62"></a> `FlashAttentionBackwardSm100.compute_loop`：`sLSE.iterator`，`cute.make_layout((self.tile_m, self.tile_n, self.Q_stage), stride=(1, 0, cute.round_up(self.tile_m, 64)))`。 [flash_bwd_sm100.py 第 2863 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2863)

<a id="args-fe1023eeb98558"></a> `FlashAttentionBackwardSm100.compute_loop`：`sdPsum.iterator`，`cute.make_layout((self.tile_m, self.tile_n, self.dO_stage), stride=(1, 0, cute.round_up(self.tile_m, 64)))`。 [flash_bwd_sm100.py 第 2870 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2870)

<a id="args-c3689bd247a098"></a> `FlashAttentionBackwardSm100.compute_loop`：`sdS.iterator`，`sdS_layout`。 [flash_bwd_sm100.py 第 2941 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2941)

<a id="args-4a59053e6bb9c2"></a> `FlashAttentionBackwardSm100.compute_loop`：`tStS.iterator`，`tStP.layout`。 [flash_bwd_sm100.py 第 2896 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2896)

<a id="args-317ae8107a712d"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tdQrdQ[None, stage].iterator`，`tdQsdQ_r2s.shape`。 [flash_bwd_sm100.py 第 3614 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3614)

<a id="args-5a20e105d0ace8"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tdQrdQ_t2r.iterator`，`tdQrdQ_shape`。 [flash_bwd_sm100.py 第 3609 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3609)

<a id="args-d135a11332fb52"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdKcdK.iterator`，`tdKcdK.layout`。 [flash_bwd_sm100.py 第 3809 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3809)

<a id="args-19d90d821e38ae"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdVcdV.iterator`，`tdVcdV.layout`。 [flash_bwd_sm100.py 第 3757 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3757)

<a id="args-e0d4e0ff32af26"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVrdKV.iterator`，`tdKVsdKV_r2s.shape`。 [flash_bwd_sm100.py 第 3999 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3999)

<a id="args-6fbe2b96d43653"></a> `FlashAttentionBackwardSm100.kernel`：`cute.recast_ptr(sK.iterator, sKt_layout.inner)`，`sKt_layout.outer`。 [flash_bwd_sm100.py 第 1307 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1307)

<a id="args-cbbcf279fd81af"></a> `FlashAttentionBackwardSm100.kernel`：`cute.recast_ptr(sQ.iterator, sQt_layout.inner, dtype=self.q_dtype)`，`sQt_layout.outer`。 [flash_bwd_sm100.py 第 1300 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1300)

<a id="args-f2415347c4a5be"></a> `FlashAttentionBackwardSm100.kernel`：`cute.recast_ptr(sdO.iterator, sdOt_layout.inner, dtype=self.do_dtype)`，`sdOt_layout.outer`。 [flash_bwd_sm100.py 第 1327 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1327)

<a id="args-c63c2bb81e2032"></a> `FlashAttentionBackwardSm100.kernel`：`cute.recast_ptr(sdSt.iterator, sdS_layout.inner)`，`sdS_layout.outer`。 [flash_bwd_sm100.py 第 1310 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1310)

<a id="args-4a557c597c26f5"></a> `FlashAttentionBackwardSm100.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_P_offset, dtype=self.do_dtype)`，`tP_layout.outer`。 [flash_bwd_sm100.py 第 1380 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1380)

<a id="args-30aa21aafc1c2f"></a> `FlashAttentionBackwardSm100.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_dS_offset, dtype=self.ds_dtype)`，`tdS_layout.outer`。 [flash_bwd_sm100.py 第 1388 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1388)

<a id="args-7201dce228cc80"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_S_offset`，`tStS.layout`。 [flash_bwd_sm100.py 第 1369 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1369)

<a id="args-c2671a0bc85263"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_dK_offset`，`tdKtdK.layout`。 [flash_bwd_sm100.py 第 1387 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1387)

<a id="args-75ed13e58ca5d6"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_dP_offset`，`tdPtdP.layout`。 [flash_bwd_sm100.py 第 1374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1374)

<a id="args-c4dbfd9957df88"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_dQ_offset`，`tdQtdQ.layout`。 [flash_bwd_sm100.py 第 1395 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1395)

<a id="args-dde8d08e0e4f3c"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_dV_offset`，`tdVtdV.layout`。 [flash_bwd_sm100.py 第 1379 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1379)

<a id="args-c5a3019758d6e0"></a> `FlashAttentionBackwardSm80.kernel`：`cute.recast_ptr(sQ.iterator, dtype=self.dtype)`，`sV_layout`。 [flash_bwd.py 第 602 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L602)

<a id="args-365e713c4117b2"></a> `FlashAttentionBackwardSm80.kernel`：`sK.iterator`，`sK_layout`。 [flash_bwd.py 第 852 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L852)

<a id="args-c4bb1306147e00"></a> `FlashAttentionBackwardSm80.kernel`：`sV.iterator`，`sV_layout`。 [flash_bwd.py 第 853 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L853)

<a id="args-2f77faa221ce74"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`acc_dK.iterator`，`tdKsdKaccum.shape`。 [flash_bwd_sm90.py 第 1736 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1736)

<a id="args-ebcc0fb79c760c"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`acc_dV.iterator`，`tdVsdVaccum.shape`。 [flash_bwd_sm90.py 第 1755 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1755)

<a id="args-c2d6c69ed01caf"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`sVaccum_ptr`，`sdKaccum_layout`。 [flash_bwd_sm90.py 第 1720 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1720)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
