# cute.make_tensor · 调用时的参数与作用域（2）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7963c65c638bf1"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.recast_ptr(tStS_slice.iterator, dtype=self.q_dtype)`，`tOrP.layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1146)

<a id="args-6e072cc947a24a"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tOtO.iterator + self.tmem_o_offset`，`tOtO_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 778 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L778)

<a id="args-32d6f8f39458c6"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tStS.iterator + self.tmem_s_offset`，`tStS.layout`。 [sm100_hd256_2cta_fmha_forward.py 第 777 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L777)

<a id="args-73c8310e379ffe"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tStS_slice.iterator`，`p_tmem_layout_staged.outer`。 [sm100_hd256_2cta_fmha_forward.py 第 1142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1142)

<a id="args-ef093cd1faa87e"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`cute.recast_ptr(tTMEM_STORErP.iterator, dtype=self.qk_acc_dtype)`，`tTMEM_STOREcS.shape`。 [sm100_hd256_2cta_fmha_forward.py 第 1657 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1657)

<a id="args-fa446b95100875"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tScS_slice.iterator`，`stats_c_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1585 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1585)

<a id="args-81c3f4fbb4a635"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tScS_slice.iterator`，`tScS_P_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1652 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1652)

<a id="args-f7c10155eef98c"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tStS_slice.iterator`，`tStS_P_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1648 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1648)

<a id="args-cc3da9442cb3bd"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tStS_slice.iterator + self.tilePlikeFP32`，`stats_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 1584 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1584)

<a id="args-e5f96e4da7caa2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`c_latent.iterator`，`c_latent_tranpose_layout`。 [mla_decode_fp16.py 第 476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L476)

<a id="args-102c65fd3f2d89"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`lse.iterator`，`cute.make_layout((lse.shape[0] * F, lse.shape[1] // F, lse.shape[2]), stride=(lse.stride[0], lse.stride[1] * F, lse.stride[2]))`。 [mla_decode_fp16.py 第 457 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L457)

<a id="args-e67bf999ed9c8a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`lse.iterator`，`cute.make_layout((lse.shape[2], lse.shape[1], lse.shape[0]), stride=(lse.stride[2], lse.stride[1], lse.stride[0]))`。 [mla_decode_fp16.py 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L415)

<a id="args-87bb844dacdee0"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`page_table.iterator`，`cute.make_layout((page_table.shape[1], page_table.shape[0]), stride=(page_table.stride[1], page_table.stride[0]))`。 [mla_decode_fp16.py 第 405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L405)

<a id="args-97d6803c6a99df"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__._fold_sq_4d`：`t.iterator`，`cute.make_layout((t.shape[0] * F, t.shape[1], t.shape[2] // F, t.shape[3]), stride=(t.stride[0], t.stride[1], t.stride[2] * F, t.stride[3]))`。 [mla_decode_fp16.py 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L435)

<a id="args-7c64442c8ed4a2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__._reinterpret_3d_kv`：`t.iterator`，`cute.make_layout((t.shape[1], t.shape[2], t.shape[0]), stride=(t.stride[1], t.stride[2], t.stride[0]))`。 [mla_decode_fp16.py 第 393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L393)

<a id="args-b5d4a4be3b2c61"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__._reinterpret_4d`：`t.iterator`，`cute.make_layout((t.shape[2], t.shape[3], t.shape[1], t.shape[0]), stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0]))`。 [mla_decode_fp16.py 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L378)

<a id="args-642f9b257055ad"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`common_params.tmem_ptr + self.tmem_o_offset`，`tOtO_layout`。 [mla_decode_fp16.py 第 2927 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2927)

<a id="args-c4bee914ade39a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_decode_fp16.py 第 2561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2561)

<a id="args-441713db640b30"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`cute.recast_ptr(rCor.iterator, dtype=cutlass.Int32)`，`rCor.layout`。 [mla_decode_fp16.py 第 2576 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2576)

<a id="args-2e9411b6e1ec74"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_decode_fp16.py 第 3037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3037)

<a id="args-39a6baa3fb9301"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`cute.recast_ptr(rCor.iterator, dtype=cutlass.Int32)`，`rCor.layout`。 [mla_decode_fp16.py 第 3051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3051)

<a id="args-791d1e412d4a52"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`acc_lse_iter`，`acc_lse_layout`。 [mla_decode_fp16.py 第 3625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3625)

<a id="args-5a978d09218b92"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`acc_o_iter`，`acc_o_layout`。 [mla_decode_fp16.py 第 3611 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3611)

<a id="args-aeaba2aa5c327c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`common_params.tmem_ptr`，`tStS_staged_fake.layout`。 [mla_decode_fp16.py 第 2077 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2077)

<a id="args-5d8f570894e553"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`tStS_staged.iterator + self.tmem_o_offset`，`tOtO_layout`。 [mla_decode_fp16.py 第 2090 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2090)

<a id="args-f0ff6cc0bb892e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`lse_scale_ptr`，`cute.make_layout(MAX_SPLITS)`。 [mla_decode_fp16.py 第 1417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1417)

<a id="args-0d25913c823fbd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`common_params.tmem_ptr`，`tStS_staged_fake.layout`。 [mla_decode_fp16.py 第 2658 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2658)

<a id="args-be4e25597b666b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`sP_wo_swizzle_iter`，`cute.make_composed_layout(sP_swizzle, 0, sP_mk_view.layout)`。 [mla_decode_fp16.py 第 2835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2835)

<a id="args-3d885cae9703cf"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tTR_rAcc_red.iterator`，`tTR_rAcc.layout`。 [mla_decode_fp16.py 第 2741 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2741)

<a id="args-93e320523b2fb6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`sVC_ptr`，`vc_smem_layout_for_tma.outer`。 [mla_decode_fp16.py 第 1006 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1006)

<a id="args-3463af6210caf6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`sVC_ptr`，`vc_smem_layout_staged.outer`。 [mla_decode_fp16.py 第 1005 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1005)

<a id="args-016ef99c15430e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`c_latent.iterator`，`c_latent_tranpose_layout`。 [mla_decode_fp8.py 第 518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L518)

<a id="args-0a8be8266ea2a8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`lse.iterator`，`cute.make_layout((lse.shape[0] * F, lse.shape[1] // F, lse.shape[2]), stride=(lse.stride[0], lse.stride[1] * F, lse.stride[2]))`。 [mla_decode_fp8.py 第 499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L499)

<a id="args-cfa421cfd737d2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`lse.iterator`，`cute.make_layout((lse.shape[2], lse.shape[1], lse.shape[0]), stride=(lse.stride[2], lse.stride[1], lse.stride[0]))`。 [mla_decode_fp8.py 第 457 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L457)

<a id="args-af202b15cb008a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`page_table.iterator`，`cute.make_layout((page_table.shape[1], page_table.shape[0]), stride=(page_table.stride[1], page_table.stride[0]))`。 [mla_decode_fp8.py 第 447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L447)

<a id="args-e37fb9c1aa27ca"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__._fold_sq_4d`：`t.iterator`，`cute.make_layout((t.shape[0] * F, t.shape[1], t.shape[2] // F, t.shape[3]), stride=(t.stride[0], t.stride[1], t.stride[2] * F, t.stride[3]))`。 [mla_decode_fp8.py 第 477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L477)

<a id="args-415e4d1df4b44f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__._reinterpret_3d_kv`：`t.iterator`，`cute.make_layout((t.shape[1], t.shape[2], t.shape[0]), stride=(t.stride[1], t.stride[2], t.stride[0]))`。 [mla_decode_fp8.py 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L435)

<a id="args-098d5cae7153c3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__._reinterpret_4d`：`t.iterator`，`cute.make_layout((t.shape[2], t.shape[3], t.shape[1], t.shape[0]), stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0]))`。 [mla_decode_fp8.py 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L420)

<a id="args-be957385cf5b77"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`common_params.tmem_ptr + self.tmem_o_offset`，`tOtO_layout`。 [mla_decode_fp8.py 第 3353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3353)

<a id="args-847bd938459a9e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_decode_fp8.py 第 2735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2735)

<a id="args-ef5af27e9cbf6f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`cute.recast_ptr(rCor.iterator, dtype=cutlass.Int32)`，`rCor.layout`。 [mla_decode_fp8.py 第 2750 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2750)

<a id="args-8a4c941c15c2d4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_decode_fp8.py 第 3463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3463)

<a id="args-1a0d5cca18eda8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`cute.recast_ptr(rCor.iterator, dtype=cutlass.Int32)`，`rCor.layout`。 [mla_decode_fp8.py 第 3477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3477)

<a id="args-23e359e842497b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`common_params.tmem_ptr`，`init_tStS_layout`。 [mla_decode_fp8.py 第 2798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2798)

<a id="args-e3ffe830a884f7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`common_params.tmem_ptr + self.correction_factor_offset`，`init_corr_layout`。 [mla_decode_fp8.py 第 2805 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2805)

<a id="args-2bdaa49328de98"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`cute.recast_ptr(init_rCor.iterator, dtype=cutlass.Int32)`，`init_rCor.layout`。 [mla_decode_fp8.py 第 2820 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2820)

<a id="args-8e654d58e735fb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`acc_lse_iter`，`acc_lse_layout`。 [mla_decode_fp8.py 第 4026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4026)

<a id="args-6c4d74a97c41a5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`acc_o_iter`，`acc_o_layout`。 [mla_decode_fp8.py 第 4012 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4012)

<a id="args-22cee61051a11f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`common_params.tmem_ptr`，`tStS_layout`。 [mla_decode_fp8.py 第 2866 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2866)

<a id="args-17c0d868051c82"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_decode_fp8.py 第 2873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2873)

<a id="args-b99eb9829ee639"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma`：`common_params.tmem_ptr`，`tStS_staged_fake.layout`。 [mla_decode_fp8.py 第 2199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2199)

<a id="args-71d4a6fc5bf46a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv_warp_body`：`common_params.tmem_ptr + self.tmem_o_offset`，`tOtO_layout`。 [mla_decode_fp8.py 第 2277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2277)

<a id="args-814700b680ba57"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`lse_scale_ptr`，`cute.make_layout(MAX_SPLITS)`。 [mla_decode_fp8.py 第 1647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1647)

<a id="args-335ebf870c0700"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`common_params.tmem_ptr`，`tStS_staged_fake.layout`。 [mla_decode_fp8.py 第 3006 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3006)

<a id="args-fa689951c52000"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`sP_wo_swizzle_iter`，`cute.make_composed_layout(sP_swizzle, 0, sP_mk_view.layout)`。 [mla_decode_fp8.py 第 3236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3236)

<a id="args-eacd3efdba8ef3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tTR_rAcc_red.iterator`，`tTR_rAcc.layout`。 [mla_decode_fp8.py 第 3092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3092)

<a id="args-ed4d4658aac1bd"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout_1`。 [mla_decode_fp8.py 第 2914 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2914)

<a id="args-4f0ef680c494b1"></a> `BlackwellMultiLatentAttentionForward.__call__`：`c_latent.iterator`，`c_latent_transpose_layout`。 [mla_decode.py 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L170)

<a id="args-5dd5753fd84e56"></a> `BlackwellMultiLatentAttentionForward.__call__`：`lse.iterator`，`cute.make_layout((lse.shape[2], lse.shape[1], lse.shape[0]), stride=(lse.stride[2], lse.stride[1], lse.stride[0]))`。 [mla_decode.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L151)

<a id="args-b5b89b3f98e4da"></a> `BlackwellMultiLatentAttentionForward.__call__`：`page_table.iterator`，`cute.make_layout((page_table.shape[1], page_table.shape[0]), stride=(page_table.stride[1], page_table.stride[0]))`。 [mla_decode.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L142)

<a id="args-df197c3da417a3"></a> `BlackwellMultiLatentAttentionForward.__call__`：`params_in.iterator`，`cute.make_layout(self.fusion.params_shape, stride=self.fusion.params_strides)`。 [mla_decode.py 第 177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L177)

<a id="args-34ee7b7b1adedc"></a> `BlackwellMultiLatentAttentionForward.__call__._reinterpret_3d_kv`：`t.iterator`，`cute.make_layout((t.shape[1], t.shape[2], t.shape[0]), stride=(t.stride[1], t.stride[2], t.stride[0]))`。 [mla_decode.py 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L130)

<a id="args-847a7967ad0589"></a> `BlackwellMultiLatentAttentionForward.__call__._reinterpret_4d`：`t.iterator`，`cute.make_layout((t.shape[2], t.shape[3], t.shape[1], t.shape[0]), stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0]))`。 [mla_decode.py 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L116)

<a id="args-8ddfe7fb786d03"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`acc_lse_iter`，`acc_lse_layout`。 [mla_decode.py 第 774 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L774)

<a id="args-370a1422e1dff0"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`acc_o_iter`，`acc_o_layout`。 [mla_decode.py 第 760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L760)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
