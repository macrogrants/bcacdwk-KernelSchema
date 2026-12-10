# cute.select · 调用时的参数与作用域（3）

按 mode 序号选择子结构，顺序影响输出坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9f6e64effa4c51"></a> `EpilogueRole.partition_output`：`self.pv_mma_tiler`，`mode=[0, 1]`。 [epilogue.py 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L57)

<a id="args-e8fdf7146aede9"></a> `EpilogueRole.run`：`self.pv_mma_tiler`，`mode=[0, 1]`。 [epilogue.py 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L143)

<a id="args-1ac749ac7eabab"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`layout`，`mode=[0, 1]`。 [_dkdv_d512_sm90.py 第 354 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L354)

<a id="args-dda32b05a475d5"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`self.sA_layout`，`mode=[0, 1]`。 [_dkdv_d512_sm90.py 第 363 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L363)

<a id="args-f0d3e7a22465cd"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`self.sK_persist_layout`，`mode=[0, 1]`。 [_dkdv_d512_sm90.py 第 351 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L351)

<a id="args-9de6fa5721bba9"></a> `FFPAAttnBwdDKDVSm90SplitD._setup_attributes`：`self.sK_persist_layout`，`mode=[0, 1]`。 [_dkdv_d512_sm90.py 第 172 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L172)

<a id="args-9d9bd8d84ad8d9"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`sK_persist_layout`，`mode=[0, 1]`。 [_dkdv_d512_sm90.py 第 604 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L604)

<a id="args-9285f2f6551e37"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 457 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L457)

<a id="args-dbc1aee259a8e4"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`self.sA_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 481 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L481)

<a id="args-84acb4f7e2551e"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`self.sA_tail_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 453 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L453)

<a id="args-f490d6899d1af0"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`self.sK_persist_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 452 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L452)

<a id="args-9415f4adc68718"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`self.sK_persist_tail_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 454 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L454)

<a id="args-f56903682137d2"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`：`self.sK_persist_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 241 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L241)

<a id="args-34a702fcdb3682"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`：`self.sK_persist_tail_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 242 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L242)

<a id="args-caeaa8f79e7bbe"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`sK_persist_layout`，`mode=[0, 1]`。 [_dkdv_d384_sm90.py 第 806 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L806)

<a id="args-56a6200d7fa174"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`self.sA_layout`，`mode=[0, 1]`。 [_dq_d512_sm90.py 第 359 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L359)

<a id="args-9764c64b1459d4"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`self.sB_layout`，`mode=[0, 1]`。 [_dq_d512_sm90.py 第 360 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L360)

<a id="args-fefeb1ba7e7aa9"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`self.sKt_half_layout`，`mode=[0, 1]`。 [_dq_d512_sm90.py 第 361 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L361)

<a id="args-d1e563ccd8242c"></a> `FFPAAttnBwdDQSm90SplitD._setup_attributes`：`sm90_utils.make_smem_layout(self.dtype, LayoutEnum.ROW_MAJOR, (self.tile_m, self.dQ_n_half), stage=1, major_mode_size=self.dQ_n_half)`，`mode=[0, 1]`。 [_dq_d512_sm90.py 第 190 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L190)

<a id="args-3d3daccf99f182"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`self.sA_layout`，`mode=[0, 1]`。 [_dq_d384_sm90.py 第 401 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L401)

<a id="args-13da6bd3c58b18"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`self.sA_tail_layout`，`mode=[0, 1]`。 [_dq_d384_sm90.py 第 402 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L402)

<a id="args-ce6493cb8f6323"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`self.sB_layout`，`mode=[0, 1]`。 [_dq_d384_sm90.py 第 403 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L403)

<a id="args-b7bd069a111072"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`self.sB_tail_layout`，`mode=[0, 1]`。 [_dq_d384_sm90.py 第 404 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L404)

<a id="args-056dc32d9fd10c"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`self.sKt_half_layout`，`mode=[0, 1]`。 [_dq_d384_sm90.py 第 405 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L405)

<a id="args-e449715ca0c68b"></a> `FFPAAttnBwdDQSm90SplitDD384._setup_attributes`：`sm90_utils.make_smem_layout(self.dtype, LayoutEnum.ROW_MAJOR, (self.tile_m, self.dQ_n_half), stage=1, major_mode_size=self.dQ_n_half)`，`mode=[0, 1]`。 [_dq_d384_sm90.py 第 231 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L231)

<a id="args-72c2acf082943e"></a> `FFPAAttnFwdSm80SplitD.__call__`：`mLSE.layout`，`mode=lse_transpose`。 [_fwd_generic_sm80.py 第 340 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L340)

<a id="args-39a00a95d11741"></a> `FFPAAttnFwdSm80SplitD.__call__`：`t.layout`，`mode=kv_transpose`。 [_fwd_generic_sm80.py 第 334 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L334)

<a id="args-49304e17057457"></a> `FFPAAttnFwdSm80SplitD.__call__`：`t.layout`，`mode=qo_transpose`。 [_fwd_generic_sm80.py 第 330 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L330)

<a id="args-60c2d496af6ddc"></a> `FFPAAttnFwdSm90SplitD.__call__`：`self.sK_layout`，`mode=[0, 1]`。 [_fwd_d512_sm90.py 第 430 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L430)

<a id="args-93b91869ce2b52"></a> `FFPAAttnFwdSm90SplitD.__call__`：`self.sO_layout`，`mode=[0, 1]`。 [_fwd_d512_sm90.py 第 482 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L482)

<a id="args-80d114185b4335"></a> `FFPAAttnFwdSm90SplitD.__call__`：`self.sQ_layout`，`mode=[0, 1]`。 [_fwd_d512_sm90.py 第 426 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L426)

<a id="args-b6cedc1c3a5e3b"></a> `FFPAAttnFwdSm90SplitD.__call__`：`self.sV_layout`，`mode=[0, 1]`。 [_fwd_d512_sm90.py 第 434 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L434)

<a id="args-75d9825d0dba9c"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`mLSE.layout`，`mode=lse_transpose`。 [_fwd_generic_sm80.py 第 1233 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1233)

<a id="args-a0d08066d72035"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`t.layout`，`mode=kv_transpose`。 [_fwd_generic_sm80.py 第 1227 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1227)

<a id="args-d72d57eaa6ff87"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`t.layout`，`mode=qo_transpose`。 [_fwd_generic_sm80.py 第 1223 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1223)

<a id="args-7b3c4236315543"></a> `FlashAttentionBackwardPreprocess.__call__`：`mX.layout`，`mode=QO_layout_transpose`。 [flash_bwd_preprocess.py 第 191 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L191)

<a id="args-b79a2e1c1447c0"></a> `FlashAttentionBackwardSm100.__call__`：`layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L683)

<a id="args-fb6877eb4e2adf"></a> `FlashAttentionBackwardSm100.__call__`：`self.sK_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 607 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L607)

<a id="args-f11631e5eb3151"></a> `FlashAttentionBackwardSm100.__call__`：`self.sKt_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 675 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L675)

<a id="args-f8446289237430"></a> `FlashAttentionBackwardSm100.__call__`：`self.sQ_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 618 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L618)

<a id="args-c738da467e6122"></a> `FlashAttentionBackwardSm100.__call__`：`self.sQt_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 662 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L662)

<a id="args-429480efa02712"></a> `FlashAttentionBackwardSm100.__call__`：`self.sV_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 627 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L627)

<a id="args-63bdd031f03a4f"></a> `FlashAttentionBackwardSm100.__call__`：`self.sdK_layout`，`mode=[0, 1]`。 [flash_bwd_sm100.py 第 567 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L567)

<a id="args-2713b3d6e2c8e5"></a> `FlashAttentionBackwardSm100.__call__`：`self.sdO_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 639 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L639)

<a id="args-6bf902eba721db"></a> `FlashAttentionBackwardSm100.__call__`：`self.sdOt_layout`，`mode=[0, 1, 2]`。 [flash_bwd_sm100.py 第 652 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L652)

<a id="args-17a0efb83a4642"></a> `FlashAttentionBackwardSm100.__call__`：`self.sdV_layout`，`mode=[0, 1]`。 [flash_bwd_sm100.py 第 574 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L574)

<a id="args-298a5a8cd9ee1c"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_dsk`，`mode=[1, 2]`。 [flash_bwd_sm100.py 第 1884 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1884)

<a id="args-c5924bd0357c61"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_dsq`，`mode=[1, 2]`。 [flash_bwd_sm100.py 第 1868 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1868)

<a id="args-cbc8877e4e1620"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_kq`，`mode=[0, 2]`。 [flash_bwd_sm100.py 第 1790 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1790)

<a id="args-d39b10e637ae12"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_kq`，`mode=[1, 2]`。 [flash_bwd_sm100.py 第 1794 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1794)

<a id="args-59cfacb863aacd"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_pdo`，`mode=[1, 2]`。 [flash_bwd_sm100.py 第 1798 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1798)

<a id="args-245bb8bb293aca"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_vdo`，`mode=[0, 2]`。 [flash_bwd_sm100.py 第 1824 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1824)

<a id="args-dc4f509f6464ab"></a> `FlashAttentionBackwardSm100.load`：`self.mma_tiler_vdo`，`mode=[1, 2]`。 [flash_bwd_sm100.py 第 1839 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1839)

<a id="args-7f2a308a326326"></a> `FlashAttentionBackwardSm90.__call__`：`layout`，`mode=[0, 1]`。 [flash_bwd_sm90.py 第 446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L446)

<a id="args-4d1230ac87578a"></a> `FlashAttentionBackwardSm90.__call__`：`self.sK_layout`，`mode=[0, 1]`。 [flash_bwd_sm90.py 第 471 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L471)

<a id="args-94552007f29bfa"></a> `FlashAttentionBackwardSm90.__call__`：`self.sQ_layout`，`mode=[0, 1]`。 [flash_bwd_sm90.py 第 465 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L465)

<a id="args-3561968d222c1e"></a> `FlashAttentionBackwardSm90.__call__`：`self.sV_layout`，`mode=[0, 1]`。 [flash_bwd_sm90.py 第 477 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L477)

<a id="args-a7ec0076dfc47d"></a> `FlashAttentionBackwardSm90.__call__`：`self.sdO_layout`，`mode=[0, 1]`。 [flash_bwd_sm90.py 第 483 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L483)

<a id="args-3188c3e2b59f5a"></a> `FlashAttentionForwardCombine.__call__`：`mLSE.layout`，`mode=LSE_layout_transpose`。 [flash_fwd_combine.py 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L255)

<a id="args-e45d5a81101a15"></a> `FlashAttentionForwardCombine.__call__`：`mLSE_partial.layout`，`mode=LSE_partial_layout_transpose`。 [flash_fwd_combine.py 第 250 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L250)

<a id="args-4cf3493a650401"></a> `FlashAttentionForwardCombine.__call__`：`mO.layout`，`mode=O_layout_transpose`。 [flash_fwd_combine.py 第 244 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L244)

<a id="args-3435bc4c681c30"></a> `FlashAttentionForwardCombine.__call__`：`mO_partial.layout`，`mode=O_partial_layout_transpose`。 [flash_fwd_combine.py 第 241 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L241)

<a id="args-ef0a721c5185e8"></a> `FlashAttentionForwardSm100.__call__`：`layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100.py 第 604 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L604)

<a id="args-6978d03d573192"></a> `FlashAttentionForwardSm100.__call__`：`mLSE.layout`，`mode=LSE_layout_transpose`。 [flash_fwd_sm100.py 第 433 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L433)

<a id="args-53f7bdb3df1413"></a> `FlashAttentionForwardSm100.__call__`：`mO.layout`，`mode=O_layout_transpose`。 [flash_fwd_sm100.py 第 429 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L429)

[返回cute.select 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
