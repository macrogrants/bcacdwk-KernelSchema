# cute.make_layout · 调用时的参数与作用域（2）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-302796aa47c1f8"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`len(self.softmax_warp_ids) * self.threads_per_warp`。 [sm100_hd256_2cta_fmha_forward.py 第 758 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L758)

<a id="args-dad343032799b8"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`self.iterations_pv`，`stride=self.pv_mma_tiler[1] // self.tmem_warp_shape_mn[1]`。 [sm100_hd256_2cta_fmha_forward.py 第 772 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L772)

<a id="args-048effdceed6b0"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`(tScS_slice.shape[0], 2)`。 [sm100_hd256_2cta_fmha_forward.py 第 1582 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1582)

<a id="args-4d835574a8eb41"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`(tScS_slice.shape[0], tilePlikeFP32)`。 [sm100_hd256_2cta_fmha_forward.py 第 1650 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1650)

<a id="args-2ee4ff61a2cfaf"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`(tStS_slice.shape[0], 2)`。 [sm100_hd256_2cta_fmha_forward.py 第 1579 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1579)

<a id="args-7538920e28922e"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`(tStS_slice.shape[0], tilePlikeFP32)`。 [sm100_hd256_2cta_fmha_forward.py 第 1646 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1646)

<a id="args-fd9877ea90c3d9"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`ex2_frg_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1609 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1609)

<a id="args-2639d3585da273"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`frg_tile`。 [sm100_hd256_2cta_fmha_forward.py 第 1675 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1675)

<a id="args-0f32558be309bb"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`(lse.shape[0] * F, lse.shape[1] // F, lse.shape[2])`，`stride=(lse.stride[0], lse.stride[1] * F, lse.stride[2])`。 [mla_decode_fp16.py 第 459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L459)

<a id="args-eda786b69a89c2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`(lse.shape[2], lse.shape[1], lse.shape[0])`，`stride=(lse.stride[2], lse.stride[1], lse.stride[0])`。 [mla_decode_fp16.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L417)

<a id="args-b6deae05806dcf"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`(page_table.shape[1], page_table.shape[0])`，`stride=(page_table.stride[1], page_table.stride[0])`。 [mla_decode_fp16.py 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L407)

<a id="args-b24dac49613531"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`self.cluster_shape_mnk`。 [mla_decode_fp16.py 第 507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L507)

<a id="args-f3d48349ec1fbf"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__._fold_sq_4d`：`(t.shape[0] * F, t.shape[1], t.shape[2] // F, t.shape[3])`，`stride=(t.stride[0], t.stride[1], t.stride[2] * F, t.stride[3])`。 [mla_decode_fp16.py 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L437)

<a id="args-25c3ca3cf56573"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__._reinterpret_3d_kv`：`(t.shape[1], t.shape[2], t.shape[0])`，`stride=(t.stride[1], t.stride[2], t.stride[0])`。 [mla_decode_fp16.py 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L395)

<a id="args-365cab0aed098c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__._reinterpret_4d`：`(t.shape[2], t.shape[3], t.shape[1], t.shape[0])`，`stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0])`。 [mla_decode_fp16.py 第 380 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L380)

<a id="args-5568720ee154c1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`common_params.L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_decode_fp16.py 第 2922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2922)

<a id="args-0e9fa08c3f8ffa"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`(tAcc.shape[0], (4, tAcc.shape[1][1]), self.mma_s_stage)`，`stride=(tAcc.stride[0], (1, tAcc.stride[1][1]), 4)`。 [mla_decode_fp16.py 第 2557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2557)

<a id="args-f2ea9068427be4"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`(tAcc.shape[0], (4, tAcc.shape[1][1]), self.p_cor_stage)`，`stride=(tAcc.stride[0], (1, tAcc.stride[1][1]), 4)`。 [mla_decode_fp16.py 第 3033 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3033)

<a id="args-824c029d68640f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`(workspace_H, split_kv, D, S, B)`，`stride=(cute.assume(split_kv * D, align), cute.assume(D, align), 1, cute.assume(split_kv * workspace_H * D, align), cute.assume(workspace_H * split_kv * S * D, align))`。 [mla_decode_fp16.py 第 3600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3600)

<a id="args-53b2015c43b578"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`(workspace_H, split_kv, S, B)`，`stride=(split_kv, 1, workspace_H * split_kv, workspace_H * split_kv * S)`。 [mla_decode_fp16.py 第 3612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3612)

<a id="args-d30e8de4f12b00"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`1`。 [mla_decode_fp16.py 第 1716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1716)

<a id="args-e00fad31556127"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`page_per_tile`。 [mla_decode_fp16.py 第 1880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1880)

<a id="args-5a92f3b6e847f6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_tile`：`page_per_tile`。 [mla_decode_fp16.py 第 1972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1972)

<a id="args-00e2666adbb515"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`common_params.L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_decode_fp16.py 第 2085 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2085)

<a id="args-779dd94927afc6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`MAX_SPLITS`。 [mla_decode_fp16.py 第 1417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1417)

<a id="args-ac112dd1715378"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`elements_per_thread`。 [mla_decode_fp16.py 第 1476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1476)

<a id="args-04c7d6d7d00226"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`lse_per_thread`。 [mla_decode_fp16.py 第 1428 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1428)

<a id="args-6c0f4e1c1f54fd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`((sP.shape[0][0], sP.shape[1]), (sP.shape[0][1], sP.shape[2], sP.shape[3]))`，`stride=((sP.stride[0][0], sP.stride[1]), (sP.stride[0][1], sP.stride[2], sP.stride[3]))`。 [mla_decode_fp16.py 第 2814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2814)

<a id="args-b96281703fc7a4"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`(1, tTR_tS_red.shape[1], tTR_tS_red.shape[2])`。 [mla_decode_fp16.py 第 2733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2733)

<a id="args-7ec4c4feb6e4ed"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`(self.mma_qk_tiler[1] // 2, self.load_pt_stage)`。 [mla_decode_fp16.py 第 1012 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1012)

<a id="args-21e2357a4daa35"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`self.num_compute_warps * self.threads_per_warp`。 [mla_decode_fp16.py 第 1016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1016)

<a id="args-8c567229975c53"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`(lse.shape[0] * F, lse.shape[1] // F, lse.shape[2])`，`stride=(lse.stride[0], lse.stride[1] * F, lse.stride[2])`。 [mla_decode_fp8.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L501)

<a id="args-07cda3af3c763c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`(lse.shape[2], lse.shape[1], lse.shape[0])`，`stride=(lse.stride[2], lse.stride[1], lse.stride[0])`。 [mla_decode_fp8.py 第 459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L459)

<a id="args-e9c53187dca627"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`(page_table.shape[1], page_table.shape[0])`，`stride=(page_table.stride[1], page_table.stride[0])`。 [mla_decode_fp8.py 第 449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L449)

<a id="args-0b5cffa875b83d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`self.cluster_shape_mnk`。 [mla_decode_fp8.py 第 549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L549)

<a id="args-dfbd71ad007c59"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__._fold_sq_4d`：`(t.shape[0] * F, t.shape[1], t.shape[2] // F, t.shape[3])`，`stride=(t.stride[0], t.stride[1], t.stride[2] * F, t.stride[3])`。 [mla_decode_fp8.py 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L479)

<a id="args-eb5765ddf20e91"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__._reinterpret_3d_kv`：`(t.shape[1], t.shape[2], t.shape[0])`，`stride=(t.stride[1], t.stride[2], t.stride[0])`。 [mla_decode_fp8.py 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L437)

<a id="args-be7423d59c3b9a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__._reinterpret_4d`：`(t.shape[2], t.shape[3], t.shape[1], t.shape[0])`，`stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0])`。 [mla_decode_fp8.py 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L422)

<a id="args-3a5eb25c27c382"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`common_params.L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_decode_fp8.py 第 3348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3348)

<a id="args-9047077953c89c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`(tAcc.shape[0], (4, tAcc.shape[1][1]), self.mma_s_stage)`，`stride=(tAcc.stride[0], (1, tAcc.stride[1][1]), 4)`。 [mla_decode_fp8.py 第 2731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2731)

<a id="args-44143af9629076"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`(tAcc.shape[0], (4, tAcc.shape[1][1]), self.p_cor_stage)`，`stride=(tAcc.stride[0], (1, tAcc.stride[1][1]), 4)`。 [mla_decode_fp8.py 第 3459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3459)

<a id="args-5dffd1f537452b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`(init_tAcc.shape[0], 4, self.mma_s_stage)`，`stride=(init_tAcc.stride[0], 1, self.tmem_corr_stage_cols)`。 [mla_decode_fp8.py 第 2801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2801)

<a id="args-51ce5c8bbd53e6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`(workspace_H, split_kv, D, S, B)`，`stride=(cute.assume(split_kv * D, align), cute.assume(D, align), 1, cute.assume(split_kv * workspace_H * D, align), cute.assume(workspace_H * split_kv * S * D, align))`。 [mla_decode_fp8.py 第 4001 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4001)

<a id="args-25684a7b8f30e7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`(workspace_H, split_kv, S, B)`，`stride=(split_kv, 1, workspace_H * split_kv, workspace_H * split_kv * S)`。 [mla_decode_fp8.py 第 4013 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4013)

<a id="args-b84379f201a9f0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`(tAcc.shape[0], 4, self.mma_s_stage)`，`stride=(tAcc.stride[0], 1, self.tmem_corr_stage_cols)`。 [mla_decode_fp8.py 第 2869 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2869)

<a id="args-3ca886382f1515"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`1`。 [mla_decode_fp8.py 第 1873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1873)

<a id="args-e52bf7f6e61c7d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_tile`：`page_per_tile`。 [mla_decode_fp8.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2039)

<a id="args-7b8fe55b874a9e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v`：`1`。 [mla_decode_fp8.py 第 1981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1981)

<a id="args-834eb272f6a9c5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v_one_k_tile`：`page_per_tile`。 [mla_decode_fp8.py 第 2129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2129)

<a id="args-57955d79fb722c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv_warp_body`：`common_params.L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_decode_fp8.py 第 2272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2272)

<a id="args-f1db9927c6664d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`MAX_SPLITS`。 [mla_decode_fp8.py 第 1647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1647)

<a id="args-46bc7346a20246"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`elements_per_thread`。 [mla_decode_fp8.py 第 1706 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1706)

<a id="args-4dc19c39965667"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`lse_per_thread`。 [mla_decode_fp8.py 第 1658 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1658)

<a id="args-a8de09c6f69581"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`((sP.shape[0][0], sP.shape[1]), (sP.shape[0][1], sP.shape[2], sP.shape[3]))`，`stride=((sP.stride[0][0], sP.stride[1]), (sP.stride[0][1], sP.stride[2], sP.stride[3]))`。 [mla_decode_fp8.py 第 3215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3215)

<a id="args-34f95213423ad4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`(1, tTR_tS_red.shape[1], tTR_tS_red.shape[2])`。 [mla_decode_fp8.py 第 3084 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3084)

<a id="args-8dc6a1c5bd67b7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`2 * self.num_compute_warps * self.threads_per_warp`。 [mla_decode_fp8.py 第 1141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1141)

<a id="args-89f30074fe1012"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`self.num_compute_warps * self.threads_per_warp`。 [mla_decode_fp8.py 第 1144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1144)

<a id="args-f45098fbd06415"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`(tAcc.shape[0], 1, self.mma_s_stage)`，`stride=(tAcc.stride[0], 1, self.tmem_corr_stage_cols)`。 [mla_decode_fp8.py 第 2910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2910)

<a id="args-4d577d19983d54"></a> `BlackwellMultiLatentAttentionForward.__call__`：`(lse.shape[2], lse.shape[1], lse.shape[0])`，`stride=(lse.stride[2], lse.stride[1], lse.stride[0])`。 [mla_decode.py 第 153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L153)

<a id="args-7561adc5acfce6"></a> `BlackwellMultiLatentAttentionForward.__call__`：`(page_table.shape[1], page_table.shape[0])`，`stride=(page_table.stride[1], page_table.stride[0])`。 [mla_decode.py 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L144)

<a id="args-ed9be4a4c6eb07"></a> `BlackwellMultiLatentAttentionForward.__call__`：`self.fusion.params_shape`，`stride=self.fusion.params_strides`。 [mla_decode.py 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L179)

<a id="args-371902212b4dec"></a> `BlackwellMultiLatentAttentionForward.__call__._reinterpret_3d_kv`：`(t.shape[1], t.shape[2], t.shape[0])`，`stride=(t.stride[1], t.stride[2], t.stride[0])`。 [mla_decode.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L132)

<a id="args-ef75dee05d26b2"></a> `BlackwellMultiLatentAttentionForward.__call__._reinterpret_4d`：`(t.shape[2], t.shape[3], t.shape[1], t.shape[0])`，`stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0])`。 [mla_decode.py 第 118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L118)

<a id="args-890f2fa39c51e8"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`(workspace_H, split_kv, D, S, B)`，`stride=(cute.assume(split_kv * D, align), cute.assume(D, align), 1, cute.assume(split_kv * workspace_H * D, align), cute.assume(workspace_H * split_kv * S * D, align))`。 [mla_decode.py 第 749 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L749)

<a id="args-9023dc47be77bb"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`(workspace_H, split_kv, S, B)`，`stride=(split_kv, 1, workspace_H * split_kv, workspace_H * split_kv * S)`。 [mla_decode.py 第 761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L761)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
