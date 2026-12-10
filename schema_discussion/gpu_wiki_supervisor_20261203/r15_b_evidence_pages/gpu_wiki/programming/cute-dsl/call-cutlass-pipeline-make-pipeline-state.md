# cutlass.pipeline.make_pipeline_state · 调用时的参数与作用域

创建带 stage 位置与 phase 的 producer/consumer 游标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6a403e5a4c187c"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.A_stage`。 [_dkdv_d512_sm90.py 第 749 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L749)

<a id="args-03c871a405fcd4"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.K_persist_chunks`。 [_dkdv_d512_sm90.py 第 752 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L752)

<a id="args-b370038c2b7e39"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.V_persist_chunks`。 [_dkdv_d512_sm90.py 第 755 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L755)

<a id="args-29d487bfac1a8e"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dkdv_d512_sm90.py 第 1053 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1053)

<a id="args-375b4a6f6ffd2e"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.K_persist_chunks`。 [_dkdv_d512_sm90.py 第 1056 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1056)

<a id="args-2787e55d640aab"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dkdv_d512_sm90.py 第 1331 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1331)

<a id="args-0dba3f6b4981c3"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.V_persist_chunks`。 [_dkdv_d512_sm90.py 第 1334 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1334)

<a id="args-49e7b8979b8c15"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.A_stage`。 [_dkdv_d384_sm90.py 第 988 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L988)

<a id="args-e39c9003f047d8"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.K_persist_chunks`。 [_dkdv_d384_sm90.py 第 991 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L991)

<a id="args-4f7288172ca9ba"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.V_persist_chunks`。 [_dkdv_d384_sm90.py 第 994 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L994)

<a id="args-1dcfacabfe514d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dkdv_d384_sm90.py 第 1453 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1453)

<a id="args-e594e61d391132"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.K_persist_chunks`。 [_dkdv_d384_sm90.py 第 1456 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1456)

<a id="args-d41c424b1b0ffa"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dkdv_d384_sm90.py 第 1807 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1807)

<a id="args-f9ce1f6e61a683"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.V_persist_chunks`。 [_dkdv_d384_sm90.py 第 1810 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1810)

<a id="args-290b879c162eb3"></a> `FFPAAttnBwdDQSm90SplitD.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.A_stage`。 [_dq_d512_sm90.py 第 768 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L768)

<a id="args-b36bc1ffaa5b0f"></a> `FFPAAttnBwdDQSm90SplitD.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.B_stage`。 [_dq_d512_sm90.py 第 771 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L771)

<a id="args-471ce2b349418f"></a> `FFPAAttnBwdDQSm90SplitD.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.Kt_stage`。 [_dq_d512_sm90.py 第 774 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L774)

<a id="args-d65e9c65381050"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dq_d512_sm90.py 第 1069 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1069)

<a id="args-1dfb03299df7b4"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.B_stage`。 [_dq_d512_sm90.py 第 1072 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1072)

<a id="args-08e8199b3fc708"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Kt_stage`。 [_dq_d512_sm90.py 第 1075 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1075)

<a id="args-c8ce578dc435e8"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dq_d512_sm90.py 第 1406 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1406)

<a id="args-b21df18c827aaa"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.B_stage`。 [_dq_d512_sm90.py 第 1409 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1409)

<a id="args-e876cea4e8d632"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Kt_stage`。 [_dq_d512_sm90.py 第 1412 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1412)

<a id="args-54366f29ed5db6"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.A_stage`。 [_dq_d384_sm90.py 第 894 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L894)

<a id="args-7111df2bff74a6"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.B_stage`。 [_dq_d384_sm90.py 第 897 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L897)

<a id="args-7aecd954e298b5"></a> `FFPAAttnBwdDQSm90SplitDD384.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.Kt_stage`。 [_dq_d384_sm90.py 第 900 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L900)

<a id="args-8f0dde18e3301a"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dq_d384_sm90.py 第 1249 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1249)

<a id="args-7b466a71a86096"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.B_stage`。 [_dq_d384_sm90.py 第 1252 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1252)

<a id="args-ee736e69289834"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Kt_stage`。 [_dq_d384_sm90.py 第 1255 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1255)

<a id="args-f24c3bfb4b3c43"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.A_stage`。 [_dq_d384_sm90.py 第 1618 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1618)

<a id="args-13c4bdc557f8cb"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.B_stage`。 [_dq_d384_sm90.py 第 1621 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1621)

<a id="args-29f41180e07142"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Kt_stage`。 [_dq_d384_sm90.py 第 1624 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1624)

<a id="args-c0c69104c9f912"></a> `FlashAttentionBackwardSm100.compute_loop`：`cutlass.pipeline.PipelineUserType.Consumer`，`2`。 [flash_bwd_sm100.py 第 2962 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2962)

<a id="args-a15e4567677697"></a> `FlashAttentionBackwardSm100.compute_loop`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Q_stage`。 [flash_bwd_sm100.py 第 2965 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2965)

<a id="args-4a8ad5fedd2c43"></a> `FlashAttentionBackwardSm100.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.Q_stage`。 [flash_bwd_sm100.py 第 1714 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1714)

<a id="args-a0ef7af458d68f"></a> `FlashAttentionBackwardSm100.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.dO_stage`。 [flash_bwd_sm100.py 第 1723 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1723)

<a id="args-67b6dc59aceab3"></a> `FlashAttentionBackwardSm100.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.single_stage`。 [flash_bwd_sm100.py 第 1720 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1720)

<a id="args-8baa3cd8a9bf01"></a> `FlashAttentionBackwardSm100.mma`：`cutlass.pipeline.PipelineUserType.Consumer`，`1`。 [flash_bwd_sm100.py 第 2345 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2345)

<a id="args-b2c41dd6221ce7"></a> `FlashAttentionBackwardSm100.mma`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Q_stage`。 [flash_bwd_sm100.py 第 2331 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2331)

<a id="args-95c88be2b68e1c"></a> `FlashAttentionBackwardSm100.mma`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.dO_stage`。 [flash_bwd_sm100.py 第 2340 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2340)

<a id="args-c28f837b3db34f"></a> `FlashAttentionBackwardSm100.mma`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.single_stage`。 [flash_bwd_sm100.py 第 2337 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2337)

<a id="args-3e4de631be5b34"></a> `FlashAttentionBackwardSm90.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.Q_stage`。 [flash_bwd_sm90.py 第 877 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L877)

<a id="args-4988b52cff5172"></a> `FlashAttentionBackwardSm90.load`：`cutlass.pipeline.PipelineUserType.Producer`，`self.dO_stage`。 [flash_bwd_sm90.py 第 880 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L880)

<a id="args-60abd30705e9ff"></a> `FlashAttentionBackwardSm90.mma`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.Q_stage`。 [flash_bwd_sm90.py 第 1297 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1297)

<a id="args-af805ce21bf6b2"></a> `FlashAttentionBackwardSm90.mma`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.dO_stage`。 [flash_bwd_sm90.py 第 1300 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1300)

[返回cutlass.pipeline.make_pipeline_state 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
