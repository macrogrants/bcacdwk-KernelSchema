# cute.size · 调用时的参数与作用域（5）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-48735a14ad8cc5"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mQ.shape[2]`。 [_dq_d512_sm90.py 第 440 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L440)

<a id="args-7896ac9800956c"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mQ.shape[3]`。 [_dq_d512_sm90.py 第 435 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L435)

<a id="args-bbd458ecdc037f"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`：`acc_S_mn`，`mode=[0]`。 [_dq_d512_sm90.py 第 1256 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1256)

<a id="args-e37a42484b10dc"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`：`acc_S_mn`，`mode=[1]`。 [_dq_d512_sm90.py 第 1258 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1258)

<a id="args-27732de156bed4"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`acc_dP_mn`，`mode=[0]`。 [_dq_d512_sm90.py 第 1618 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1618)

<a id="args-65799b65b9f656"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`acc_dP_mn`，`mode=[1]`。 [_dq_d512_sm90.py 第 1620 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1620)

<a id="args-d4ec3db1716474"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mCuSeqlensQ.shape[0] - 1`。 [_dq_d384_sm90.py 第 512 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L512)

<a id="args-c6589cedd2168d"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mK.shape[0]`。 [_dq_d384_sm90.py 第 518 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L518)

<a id="args-eb40caa8f6239c"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mQ.shape[0]`。 [_dq_d384_sm90.py 第 509 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L509)

<a id="args-6d711738947200"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mQ.shape[2]`。 [_dq_d384_sm90.py 第 515 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L515)

<a id="args-25acc4ed9d41f9"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mQ.shape[3]`。 [_dq_d384_sm90.py 第 510 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L510)

<a id="args-3d500e188ec997"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`：`acc_S_mn`，`mode=[0]`。 [_dq_d384_sm90.py 第 1462 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1462)

<a id="args-0e954d9f97bd51"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`：`acc_S_mn`，`mode=[1]`。 [_dq_d384_sm90.py 第 1464 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1464)

<a id="args-4447aa0f2b83dc"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`acc_dP_mn`，`mode=[0]`。 [_dq_d384_sm90.py 第 1862 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1862)

<a id="args-281156e3c4bd30"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`acc_dP_mn`，`mode=[1]`。 [_dq_d384_sm90.py 第 1864 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1864)

<a id="args-5d53c23f63dc36"></a> `FFPAAttnBwdPreprocess.kernel`：`PdP_sum`。 [_bwd_preprocess.py 第 331 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L331)

<a id="args-32720bb55a7b7d"></a> `FFPAAttnBwdPreprocess.kernel`：`tOrO`，`mode=[1]`。 [_bwd_preprocess.py 第 318 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L318)

<a id="args-7cdc5a52e82afb"></a> `FFPAAttnBwdPreprocess.kernel`：`tOrO.shape[1]`。 [_bwd_preprocess.py 第 299 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L299)

<a id="args-735a4457dc1143"></a> `FFPAAttnFwdSm80SplitD.__call__`：`mK.shape[0]`。 [_fwd_generic_sm80.py 第 353 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L353)

<a id="args-81230d9ac5a148"></a> `FFPAAttnFwdSm80SplitD.__call__`：`mQ.shape[0]`。 [_fwd_generic_sm80.py 第 356 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L356)

<a id="args-1967c229b3b937"></a> `FFPAAttnFwdSm80SplitD.__call__`：`mQ.shape[2]`。 [_fwd_generic_sm80.py 第 350 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L350)

<a id="args-7d4d7355494001"></a> `FFPAAttnFwdSm80SplitD.load_K`：`tKsK.shape[1]`。 [_fwd_generic_sm80.py 第 861 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L861)

<a id="args-32dc5256aa84d1"></a> `FFPAAttnFwdSm80SplitD.load_Q`：`tQsQ.shape[1]`。 [_fwd_generic_sm80.py 第 844 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L844)

<a id="args-ac4161d0dc9e7b"></a> `FFPAAttnFwdSm80SplitD.load_V`：`tVsV.shape[1]`。 [_fwd_generic_sm80.py 第 878 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L878)

<a id="args-35e7dbd8604e91"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`tOrO.shape[1]`。 [_fwd_generic_sm80.py 第 973 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L973)

<a id="args-93c2cf9c1557dc"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`taccOgLSE.shape[1]`。 [_fwd_generic_sm80.py 第 954 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L954)

<a id="args-b125d7e27aeae8"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mCuSeqlensQ.shape[0] - 1`。 [_fwd_d512_sm90.py 第 497 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L497)

<a id="args-73f8b5f3fc4090"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mK.shape[0]`。 [_fwd_d512_sm90.py 第 499 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L499)

<a id="args-1f30559af0c35c"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mQ.shape[0]`。 [_fwd_d512_sm90.py 第 494 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L494)

<a id="args-214518055e9dd1"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mQ.shape[2]`。 [_fwd_d512_sm90.py 第 495 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L495)

<a id="args-8f84f26ab49c2c"></a> `FFPAAttnFwdSm90SplitD.__call__`：`mQ.shape[3]`。 [_fwd_d512_sm90.py 第 496 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L496)

<a id="args-3d221ccf43b36d"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`taccOgLSE.shape[1]`。 [_fwd_d512_sm90.py 第 1809 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1809)

<a id="args-06d50824becee7"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`qk_acc_shape[0][0]`。 [_fwd_d512_sm90.py 第 1080 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1080)

<a id="args-9188b595c2a767"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`qk_acc_shape[1]`。 [_fwd_d512_sm90.py 第 1081 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1081)

<a id="args-4075dd41de1594"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`mK.shape[0]`。 [_fwd_generic_sm80.py 第 1246 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1246)

<a id="args-44531c7e4eacb0"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`mQ.shape[0]`。 [_fwd_generic_sm80.py 第 1249 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1249)

<a id="args-b3b006cbe645b0"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`mQ.shape[2]`。 [_fwd_generic_sm80.py 第 1243 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1243)

<a id="args-81bc21d4f5533b"></a> `FFPAAttnSm80SplitDPersistQ.load_K`：`tKsK.shape[1]`。 [_fwd_generic_sm80.py 第 1732 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1732)

<a id="args-1a0e430f894ec5"></a> `FFPAAttnSm80SplitDPersistQ.load_Q_full`：`tQsQ.shape[1]`。 [_fwd_generic_sm80.py 第 1713 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1713)

<a id="args-e805d13b1bb4b7"></a> `FFPAAttnSm80SplitDPersistQ.load_V`：`tVsV.shape[1]`。 [_fwd_generic_sm80.py 第 1749 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1749)

<a id="args-2db468f942bf64"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`tOrO.shape[1]`。 [_fwd_generic_sm80.py 第 1844 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1844)

<a id="args-20a51b7b68e7ae"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`taccOgLSE.shape[1]`。 [_fwd_generic_sm80.py 第 1825 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1825)

<a id="args-7143fb045887bd"></a> `FlashAttentionBackwardPostprocess.kernel`：`acc`。 [flash_bwd_postprocess.py 第 512 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L512)

<a id="args-f47dc324dd958b"></a> `FlashAttentionBackwardPostprocess.kernel`：`sdQaccum`。 [flash_bwd_postprocess.py 第 312 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L312)

<a id="args-2461932f2d375c"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ.shape[1]`。 [flash_bwd_postprocess.py 第 580 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L580)

<a id="args-0b8c341d05497b"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ_fp32`，`mode=[1]`。 [flash_bwd_postprocess.py 第 413 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L413)

<a id="args-a2ced307ce9d4f"></a> `FlashAttentionBackwardPreprocess.__call__`：`mO.shape[0]`。 [flash_bwd_preprocess.py 第 249 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L249)

<a id="args-7f214ccc500e4a"></a> `FlashAttentionBackwardPreprocess.kernel`：`PdP_sum`。 [flash_bwd_preprocess.py 第 407 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L407)

<a id="args-899faddb656256"></a> `FlashAttentionBackwardPreprocess.kernel`：`tOrO`，`mode=[1]`。 [flash_bwd_preprocess.py 第 394 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L394)

<a id="args-b3d27c82a8673a"></a> `FlashAttentionBackwardPreprocess.kernel`：`tOrO.shape[1]`。 [flash_bwd_preprocess.py 第 377 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L377)

<a id="args-b89a065b06b756"></a> `FlashAttentionBackwardSm100.__call__`：`mCuSeqlensK.shape[0] - 1`。 [flash_bwd_sm100.py 第 715 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L715)

<a id="args-bae54f6ff2b3fb"></a> `FlashAttentionBackwardSm100.__call__`：`mK.shape[0]`。 [flash_bwd_sm100.py 第 711 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L711)

<a id="args-dd4bd9c8bf7886"></a> `FlashAttentionBackwardSm100.__call__`：`mK.shape[3]`。 [flash_bwd_sm100.py 第 713 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L713)

<a id="args-d1f2941cfda390"></a> `FlashAttentionBackwardSm100.__call__`：`mQ.shape[0]`。 [flash_bwd_sm100.py 第 717 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L717)

<a id="args-7f1adbcb3e477f"></a> `FlashAttentionBackwardSm100.__call__`：`mQ.shape[2]`。 [flash_bwd_sm100.py 第 712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L712)

<a id="args-2ef41942d6f8a5"></a> `FlashAttentionBackwardSm100.__call__`：`self.cluster_layout_vmnk.shape[1]`。 [flash_bwd_sm100.py 第 549 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L549)

<a id="args-a6ac8f1b912013"></a> `FlashAttentionBackwardSm100.__call__`：`self.cluster_shape_mnk`。 [flash_bwd_sm100.py 第 1002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1002)

<a id="args-3fef129bcfc06d"></a> `FlashAttentionBackwardSm100._setup_attributes`：`self.cluster_shape_mn`。 [flash_bwd_sm100.py 第 257 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L257)

<a id="args-b3f4341ca36c43"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r`，`mode=[1]`。 [flash_bwd_sm100.py 第 3100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3100)

<a id="args-606fcf585d979c"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSrS_t2r`，`mode=[0]`。 [flash_bwd_sm100.py 第 3116 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3116)

<a id="args-e5d7d2c5527d58"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdKgdK[None, 0, 0]`。 [flash_bwd_sm100.py 第 3409 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3409)

<a id="args-42e8fd4e57b891"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdP_cur`。 [flash_bwd_sm100.py 第 3221 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3221)

<a id="args-4e762101191dec"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdP_t2r`，`mode=[0]`。 [flash_bwd_sm100.py 第 3179 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3179)

<a id="args-0f0def5edb8ad1"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tdQrdQ`，`mode=[1]`。 [flash_bwd_sm100.py 第 3611 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3611)

<a id="args-b9dd153fca21a8"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tdQrdQ_t2r_shape`，`mode=[1]`。 [flash_bwd_sm100.py 第 3487 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3487)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
