# cutlass.pipeline.CooperativeGroup · 调用时的参数与作用域

指定 pipeline 的线程或线程块参与组，成员数要和 arrival 口径配对。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-eb67c8fc04993b"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`cutlass.pipeline.Agent.Thread`。 [_dkdv_d512_sm90.py 第 536 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L536)

<a id="args-94667becc9880d"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_mma_threads // cute.arch.WARP_SIZE`。 [_dkdv_d512_sm90.py 第 550 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L550)

<a id="args-ba467e01110259"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_threads_per_warp_group // cute.arch.WARP_SIZE`。 [_dkdv_d512_sm90.py 第 542 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L542)

<a id="args-3149835ef5c475"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`cutlass.pipeline.Agent.Thread`。 [_dkdv_d384_sm90.py 第 729 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L729)

<a id="args-a2e93dfd4bfcf6"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_mma_threads // cute.arch.WARP_SIZE`。 [_dkdv_d384_sm90.py 第 743 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L743)

<a id="args-34fa59a0ea70a7"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_threads_per_warp_group // cute.arch.WARP_SIZE`。 [_dkdv_d384_sm90.py 第 735 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L735)

<a id="args-c8c6d493105cc2"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`cutlass.pipeline.Agent.Thread`。 [_dq_d512_sm90.py 第 549 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L549)

<a id="args-2f2b743cd7066c"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_mma_threads // cute.arch.WARP_SIZE`。 [_dq_d512_sm90.py 第 553 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L553)

<a id="args-e9596c5695ca77"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`cutlass.pipeline.Agent.Thread`。 [_dq_d384_sm90.py 第 645 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L645)

<a id="args-c01fb072695170"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_mma_threads // cute.arch.WARP_SIZE`。 [_dq_d384_sm90.py 第 649 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L649)

<a id="args-0f416a0f33657b"></a> `FlashAttentionBackwardSm100.kernel`：`cutlass.pipeline.Agent.Thread`，`len([self.load_warp_id])`。 [flash_bwd_sm100.py 第 1220 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1220)

<a id="args-1667269ea880aa"></a> `FlashAttentionBackwardSm100.kernel`：`cutlass.pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [flash_bwd_sm100.py 第 1163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1163)

<a id="args-7def3a09532a36"></a> `FlashAttentionBackwardSm100.kernel`：`cutlass.pipeline.Agent.Thread`，`len([self.mma_warp_id]) * self.num_mcast_ctas_b`。 [flash_bwd_sm100.py 第 1224 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1224)

<a id="args-691d2b7d713d74"></a> `FlashAttentionBackwardSm100.kernel`：`cutlass.pipeline.Agent.Thread`，`len(self.compute_warp_ids) * 1`。 [flash_bwd_sm100.py 第 1227 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1227)

<a id="args-bf849e457e76cc"></a> `FlashAttentionBackwardSm100.kernel`：`cutlass.pipeline.Agent.Thread`，`len(self.compute_warp_ids) * self.cta_group_size`。 [flash_bwd_sm100.py 第 1166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1166)

<a id="args-77a454ab6afc4c"></a> `FlashAttentionBackwardSm100.kernel`：`cutlass.pipeline.Agent.Thread`，`len(self.reduce_warp_ids) * self.cta_group_size`。 [flash_bwd_sm100.py 第 1190 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1190)

<a id="args-6336ee16149b53"></a> `FlashAttentionBackwardSm90.kernel`：`cutlass.pipeline.Agent.Thread`。 [flash_bwd_sm90.py 第 682 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L682)

<a id="args-0a819f8eabcdb6"></a> `FlashAttentionBackwardSm90.kernel`：`cutlass.pipeline.Agent.Thread`，`self.num_mma_threads // cute.arch.WARP_SIZE`。 [flash_bwd_sm90.py 第 683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L683)

<a id="args-ec8a55bd80d939"></a> `kernel`：`cutlass.pipeline.Agent.Thread`，`1`。 [racecheck_repro_1d_bulk.py 第 33 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L33)

<a id="args-92e31c9259535a"></a> `make_sm100_thread_cooperative_group`：`cutlass.pipeline.Agent.Thread`，`size`。 [tile_scheduler.py 第 1647 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1647)

[返回cutlass.pipeline.CooperativeGroup 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
