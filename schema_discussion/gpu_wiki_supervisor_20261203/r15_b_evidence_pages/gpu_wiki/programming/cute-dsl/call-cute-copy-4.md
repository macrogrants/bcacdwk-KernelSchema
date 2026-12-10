# cute.copy · 调用时的参数与作用域（4）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f39ae266bf9d98"></a> `DenseGemmKernel.kernel`：`tma_atom_b`，`tBgB[None, producer_handle.count]`，`tBsB[None, producer_handle.index]`，`tma_bar_ptr=producer_handle.barrier`，`mcast_mask=b_full_mcast_mask`。 [dense_gemm.py 第 765 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L765)

<a id="args-142bab26d3dfc2"></a> `DenseGemmKernel.kernel`：`tma_atom_b`，`tBgB_k`，`tBsB_pipe`，`tma_bar_ptr=mainloop_pipeline.producer_get_barrier(mainloop_producer_state)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2134)

<a id="args-1f42a650e94d40"></a> `DenseGemmKernel.kernel`：`tma_atom_c`，`bSG_sD[None, epi_buffer]`，`bSG_gD[None, gmem_coord]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1839)

<a id="args-9bcd2a164d4f2d"></a> `DenseGemmKernel.kernel`：`tma_atom_sfa`，`tAgSFA_k`，`tAsSFA_pipe`，`tma_bar_ptr=mainloop_pipeline.producer_get_barrier(mainloop_producer_state)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2125)

<a id="args-a0fc91fce8f5af"></a> `DenseGemmKernel.kernel`：`tma_atom_sfb`，`tBgSFB_k`，`tBsSFB_pipe`，`tma_bar_ptr=mainloop_pipeline.producer_get_barrier(mainloop_producer_state)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2142)

<a id="args-60b17bb8480409"></a> `EpilogueRole.store_tile`：`tma_atom_o`，`tOsO_slice`，`tOgO_slice`。 [epilogue.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L76)

<a id="args-01f419dc355299"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.load_m_tile`：`gmem_thr_copy`，`tGsG[None, m, None]`，`tSsS[None, m, None]`。 [_dkdv_generic_sm80.py 第 803 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L803)

<a id="args-bbe045954eb8fc"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.load_n_tile`：`gmem_thr_copy`，`tGsG[None, n, None]`，`tSsS[None, n, None]`。 [_dkdv_generic_sm80.py 第 821 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L821)

<a id="args-9451b42a262402"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`rDK`，`tDgDK`。 [_dkdv_generic_sm80.py 第 923 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L923)

<a id="args-c245eb7f55abdb"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`rDK[None, n, None]`，`tDgDK[None, n, None]`。 [_dkdv_generic_sm80.py 第 928 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L928)

<a id="args-cb31cb1e0e888f"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`rDV`，`tDgDV`。 [_dkdv_generic_sm80.py 第 924 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L924)

<a id="args-21adf45e2a8aad"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`rDV[None, n, None]`，`tDgDV[None, n, None]`。 [_dkdv_generic_sm80.py 第 931 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L931)

<a id="args-0d089947789fdb"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`tDgDK`，`rOldDK`。 [_dkdv_generic_sm80.py 第 911 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L911)

<a id="args-6f4dab9c5c0ae6"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`tDgDK[None, n, None]`，`rOldDK[None, n, None]`。 [_dkdv_generic_sm80.py 第 904 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L904)

<a id="args-abb868a3681238"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`tDgDV`，`rOldDV`。 [_dkdv_generic_sm80.py 第 912 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L912)

<a id="args-660bc1b4418274"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`gmem_copy_atom_DKV`，`tDgDV[None, n, None]`，`rOldDV[None, n, None]`。 [_dkdv_generic_sm80.py 第 907 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L907)

<a id="args-8465fdbd1fa47e"></a> `FFPAAttnBwdDQSm80SplitDGeneric.load_m_tile`：`gmem_thr_copy`，`tGsG[None, m, None]`，`tSsS[None, m, None]`。 [_dq_generic_sm80.py 第 685 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L685)

<a id="args-312815f34c3f1e"></a> `FFPAAttnBwdDQSm80SplitDGeneric.load_n_tile`：`gmem_thr_copy`，`tGsG[None, n, None]`，`tSsS[None, n, None]`。 [_dq_generic_sm80.py 第 703 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L703)

<a id="args-f51b2bfe4f32f4"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`gmem_copy_atom_DQ`，`rDQ`，`tDgDQ`。 [_dq_generic_sm80.py 第 780 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L780)

<a id="args-184a768f64c08b"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`gmem_copy_atom_DQ`，`rDQ[None, m, None]`，`tDgDQ[None, m, None]`。 [_dq_generic_sm80.py 第 784 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L784)

<a id="args-2d5fb5d4e35f88"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`gmem_copy_atom_DQ`，`tDgDQ`，`rOldDQ`。 [_dq_generic_sm80.py 第 775 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L775)

<a id="args-17615168583630"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`gmem_copy_atom_DQ`，`tDgDQ[None, m, None]`，`rOldDQ[None, m, None]`。 [_dq_generic_sm80.py 第 771 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L771)

<a id="args-b00fd8772ef629"></a> `FFPAAttnBwdPreprocess.kernel`：`gmem_tiled_copy_dQaccum`，`zero`，`tdQgdQaccum`。 [_bwd_preprocess.py 第 355 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L355)

<a id="args-ac2c85b002eb90"></a> `FFPAAttnFwdSm80SplitD.load_K`：`gmem_thr_copy`，`tKgK[None, n, None]`，`tKsK[None, n, None]`。 [_fwd_generic_sm80.py 第 863 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L863)

<a id="args-7d97549939deda"></a> `FFPAAttnFwdSm80SplitD.load_Q`：`gmem_thr_copy`，`tQgQ[None, m, None]`，`tQsQ[None, m, None]`。 [_fwd_generic_sm80.py 第 846 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L846)

<a id="args-ed6398cabd6c6b"></a> `FFPAAttnFwdSm80SplitD.load_V`：`gmem_thr_copy`，`tVgV[None, n, None]`，`tVsV[None, n, None]`。 [_fwd_generic_sm80.py 第 880 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L880)

<a id="args-8f6bb611d80496"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`gmem_tiled_copy_O`，`tOrO[None, rest_m, None]`，`tOgO[None, rest_m, None]`。 [_fwd_generic_sm80.py 第 976 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L976)

<a id="args-4a67f13b334966"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`smem_copy_atom_O`，`taccOrO`，`taccOsO`。 [_fwd_generic_sm80.py 第 929 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L929)

<a id="args-523683eb251a40"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`：`smem_copy_atom_P`，`smem_thr_copy_P.retile(tOrP)`，`smem_thr_copy_P.partition_D(sP[None, None, p_stage])`。 [_fwd_d512_sm90.py 第 1458 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1458)

<a id="args-f35437d7801c61"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`smem_copy_atom_O`，`taccOrO`，`taccOsO`。 [_fwd_d512_sm90.py 第 1832 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1832)

<a id="args-21616f08e04c27"></a> `FFPAAttnSm80SplitDPersistQ.load_K`：`gmem_thr_copy`，`tKgK[None, n, None]`，`tKsK[None, n, None]`。 [_fwd_generic_sm80.py 第 1734 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1734)

<a id="args-fee97606e489c3"></a> `FFPAAttnSm80SplitDPersistQ.load_Q_full`：`gmem_thr_copy`，`tQgQ[None, m, None]`，`tQsQ[None, m, None]`。 [_fwd_generic_sm80.py 第 1715 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1715)

<a id="args-8d7112af2823a6"></a> `FFPAAttnSm80SplitDPersistQ.load_V`：`gmem_thr_copy`，`tVgV[None, n, None]`，`tVsV[None, n, None]`。 [_fwd_generic_sm80.py 第 1751 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1751)

<a id="args-e1e92b660cfb68"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`gmem_tiled_copy_O`，`tOrO[None, rest_m, None]`，`tOgO[None, rest_m, None]`。 [_fwd_generic_sm80.py 第 1847 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1847)

<a id="args-d30a4b12408fd6"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`smem_copy_atom_O`，`taccOrO`，`taccOsO`。 [_fwd_generic_sm80.py 第 1800 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1800)

<a id="args-e634dd9d3e0698"></a> `FlashAttentionBackwardPostprocess.kernel`：`g2s_thr_copy`，`tdQgdQ[None, None, 0]`，`sdQaccum_g2s[None, None, smem_buf]`。 [flash_bwd_postprocess.py 第 447 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L447)

<a id="args-cacd21eacc35b3"></a> `FlashAttentionBackwardPostprocess.kernel`：`g2s_tiled_copy_dQaccum`，`tdQgdQaccum`，`tdQsdQaccumg2s`。 [flash_bwd_postprocess.py 第 496 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L496)

<a id="args-aa45175c869251"></a> `FlashAttentionBackwardPostprocess.kernel`：`gmem_tiled_copy_dQ`，`tdQrdQ[None, rest_m, None]`，`tdQgdQ[None, rest_m, None]`，`pred=tdQpdQ[None, rest_m, None]`。 [flash_bwd_postprocess.py 第 582 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L582)

<a id="args-05c1ad4b82fdf6"></a> `FlashAttentionBackwardPostprocess.kernel`：`r2s_tiled_copy`，`tdQrdQ_r2s[None, None, None, 0]`，`tdQsdQ_r2s[None, None, None, 0]`。 [flash_bwd_postprocess.py 第 484 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L484)

<a id="args-16f96cb4d6195f"></a> `FlashAttentionBackwardPostprocess.kernel`：`s2r_thr_copy`，`sdQaccum_src`，`tdQrdQ_r2s_cpy`。 [flash_bwd_postprocess.py 第 467 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L467)

<a id="args-977e42d25b3db6"></a> `FlashAttentionBackwardPostprocess.kernel`：`thr_copy_r2s_dQ`，`taccdQrdQ`，`taccdQsdQ`。 [flash_bwd_postprocess.py 第 566 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L566)

<a id="args-74ba6feef715f3"></a> `FlashAttentionBackwardPreprocess.kernel`：`gmem_tiled_copy_dQaccum`，`zero`，`tdQgdQaccum`。 [flash_bwd_preprocess.py 第 431 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L431)

<a id="args-8e00906d4e57fa"></a> `FlashAttentionBackwardSm100.compute_loop`：`gmem_tiled_copy_zero_dK`，`zero`，`tdKgdK[None, i, j]`。 [flash_bwd_sm100.py 第 3417 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3417)

<a id="args-31e2acf4ac96ef"></a> `FlashAttentionBackwardSm100.compute_loop`：`gmem_tiled_copy_zero_dV`，`zero`，`tdVgdV[None, i, j]`。 [flash_bwd_sm100.py 第 3423 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3423)

<a id="args-05177cc0a194f9"></a> `FlashAttentionBackwardSm100.compute_loop`：`thr_copy_r2t`，`tSrP_r2t_f32[None, stage, None, None]`，`tStP_r2t[None, stage, None, None]`。 [flash_bwd_sm100.py 第 3137 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3137)

<a id="args-b791c28949eba8"></a> `FlashAttentionBackwardSm100.compute_loop`：`thr_copy_r2t`，`tdPrdS_r2t_f32`，`tdPtdS_r2t[None, stage, 0, 0]`。 [flash_bwd_sm100.py 第 3235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3235)

<a id="args-39dd2060b60e40"></a> `FlashAttentionBackwardSm100.compute_loop`：`thr_copy_t2r`，`tStS_t2r`，`tSrS_t2r`。 [flash_bwd_sm100.py 第 3055 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3055)

<a id="args-2335676f64e7a5"></a> `FlashAttentionBackwardSm100.compute_loop`：`thr_copy_t2r`，`tdPtdP_t2r[None, stage, None, None]`，`tdPrdP_t2r`。 [flash_bwd_sm100.py 第 3168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3168)

<a id="args-30bc228e13fffd"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`thr_copy_dQaccum_r2s`，`tdQrdQ_r2s`，`tdQsdQ_r2s`。 [flash_bwd_sm100.py 第 3615 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3615)

<a id="args-4e7cd521dcd46f"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`thr_copy_t2r`，`tdQtdQ_t2r`，`tdQrdQ_t2r`。 [flash_bwd_sm100.py 第 3594 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3594)

<a id="args-3e783e358667b0"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`thr_tmem_ld_dV`，`tdVtdV_t2r`，`tdVrdV_t2r`。 [flash_bwd_sm100.py 第 3763 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3763)

<a id="args-6bed7ac575a7ed"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tiled_gmem_store_dK`，`tdKrdK_r2s`，`tdKgdK_r2g`。 [flash_bwd_sm100.py 第 3845 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3845)

<a id="args-a643f225784dee"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tiled_gmem_store_dV`，`tdVrdV_r2s`，`tdVgdV_r2g`。 [flash_bwd_sm100.py 第 3791 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3791)

<a id="args-559b647dc5200f"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tiled_tmem_ld_dK`，`tdKtdK_t2r`，`tdKrdK_t2r`。 [flash_bwd_sm100.py 第 3815 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3815)

<a id="args-dcfc3ee243eb9a"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`thr_copy_r2s_dKV`，`tdKVrdKV_r2s`，`tdKVsdKV_r2s`。 [flash_bwd_sm100.py 第 4000 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4000)

<a id="args-9350c20ecc1835"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`thr_copy_t2r`，`tdKVtdKV_t2r`，`tdKVrdKV_t2r`。 [flash_bwd_sm100.py 第 3986 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3986)

<a id="args-a918c867ae505e"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tma_atom_dKV`，`tdKVsdKV`，`tdKVgdKV[None, epi_stage]`。 [flash_bwd_sm100.py 第 4007 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4007)

<a id="args-39f8981365fb05"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`smem_copy_params.r2s_thr_copy_PdS`，`tPrP`，`smem_copy_params.tPsP`。 [flash_bwd.py 第 977 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L977)

<a id="args-a1aa3709636c2f"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`smem_copy_params.r2s_thr_copy_PdS`，`tdSrdS`，`smem_copy_params.tdSsdS`。 [flash_bwd.py 第 985 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L985)

<a id="args-ec0b242a6046cf"></a> `FlashAttentionBackwardSm80.epilogue`：`gmem_tiled_copy_dK`，`tdKrdK[None, rest_m, None]`，`tdKgdK[None, rest_m, None]`，`pred=tdKpdK[None, rest_m, None] if cutlass.const_expr(self.check_hdim_oob) else None`。 [flash_bwd.py 第 1138 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1138)

<a id="args-852370c7981aa8"></a> `FlashAttentionBackwardSm80.epilogue`：`gmem_tiled_copy_dV`，`tdVrdV[None, rest_m, None]`，`tdVgdV[None, rest_m, None]`，`pred=tdVpdV[None, rest_m, None] if cutlass.const_expr(self.check_hdim_v_oob) else None`。 [flash_bwd.py 第 1146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1146)

<a id="args-5870e953324d8b"></a> `FlashAttentionBackwardSm80.epilogue`：`smem_copy_atom_dKV`，`taccdKrdK`，`taccdKsdK`。 [flash_bwd.py 第 1094 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1094)

<a id="args-9c7c4beccf5d36"></a> `FlashAttentionBackwardSm80.epilogue`：`smem_copy_atom_dKV`，`taccdVrdV`，`taccdVsdV`。 [flash_bwd.py 第 1093 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1093)

<a id="args-249054ddc056bb"></a> `FlashAttentionBackwardSm80.kernel`：`smem_thr_copy_KV`，`tdPsV`，`tdPrV_copy_view`。 [flash_bwd.py 第 805 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L805)

<a id="args-63c4005bbf5030"></a> `FlashAttentionBackwardSm80.load_K`：`gmem_thr_copy`，`tKgK[None, n, None]`，`tKsK[None, n, None]`，`pred=predicate`。 [flash_bwd.py 第 1206 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1206)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
