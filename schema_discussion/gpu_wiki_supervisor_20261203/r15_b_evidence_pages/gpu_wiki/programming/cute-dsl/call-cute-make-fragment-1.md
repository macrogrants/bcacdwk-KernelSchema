# cute.make_fragment · 调用时的参数与作用域（1）

为所选操作数和映射创建寄存器 fragment。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8638d9a1d47778"></a> `DenseGemmKernel._predicate_cpasync_rows`：`cute.make_layout((cute.size(tCc, mode=[0, 1]), cute.size(tCc, mode=[1]), cute.size(tCc, mode=[2])), stride=(cute.size(tCc, mode=[2]), 0, 1))`，`cutlass.Boolean`。 [dense_blockscaled_gemm_sm120_b12x.py 第 747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L747)

<a id="args-eafdd7f5e5173c"></a> `DenseGemmKernel._scale_copy_2d`：`cute.make_layout(tS.shape)`，`cutlass.Boolean`。 [dense_blockscaled_gemm_sm120_b12x.py 第 799 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L799)

<a id="args-57e1b97031b643"></a> `FlashAttentionBackwardPostprocess.kernel`：`acc_shape`，`cutlass.Float32`。 [flash_bwd_postprocess.py 第 511 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L511)

<a id="args-52712dce94cd5b"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ.shape`，`cutlass.Float32`。 [flash_bwd_postprocess.py 第 399 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L399)

<a id="args-aa34cc48d1d352"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ_t2r_shape`，`Float32`。 [flash_bwd_postprocess.py 第 527 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L527)

<a id="args-8beecf98fcda5a"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQsdQ_r2s.shape`，`self.dtype`。 [flash_bwd_postprocess.py 第 411 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L411)

<a id="args-6f089aff1e2fc3"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScP_r2t.shape`，`Float32`。 [flash_bwd_sm100.py 第 3096 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3096)

<a id="args-3a1da36671d82b"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3045 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3045)

<a id="args-f0723388278829"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r[None, 0, 0, 0].shape`，`Float32`。 [flash_bwd_sm100.py 第 3038 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3038)

<a id="args-d346988597e27f"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r[None, 0, None, None].shape`，`Float32`。 [flash_bwd_sm100.py 第 3158 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3158)

<a id="args-3884a87ac96f77"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tdQrdQ_t2r_shape`，`Float32`。 [flash_bwd_sm100.py 第 3537 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3537)

<a id="args-8e3e0fa246e08f"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdKcdK_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3754 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3754)

<a id="args-8c97cf0be4b01d"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdKrdK_t2r.shape`，`self.dk_dtype`。 [flash_bwd_sm100.py 第 3772 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3772)

<a id="args-095ca92e7d744c"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdVcdV_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3702 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3702)

<a id="args-accc811762c7d0"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdVrdV_t2r.shape`，`self.dv_dtype`。 [flash_bwd_sm100.py 第 3719 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3719)

<a id="args-8be00ecb6ecabe"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVcdKV_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3919 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3919)

<a id="args-a91db5cf27a232"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVrdKV_t2r.shape`，`dtype`。 [flash_bwd_sm100.py 第 3935 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3935)

<a id="args-b6819ea40e1f1c"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_shape_SdP`，`cutlass.Float32`。 [flash_bwd.py 第 882 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L882)

<a id="args-b9a60f259c5801"></a> `FlashAttentionBackwardSm80.compute_one_m_block.dQ_mma`：`acc_shape_dQ`，`cutlass.Float32`。 [flash_bwd.py 第 966 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L966)

<a id="args-2b7a8f4a2a29b7"></a> `FlashAttentionBackwardSm80.kernel`：`acc_shape_dK`，`cutlass.Float32`。 [flash_bwd.py 第 636 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L636)

<a id="args-b9dcb9edff11fd"></a> `FlashAttentionBackwardSm80.kernel`：`acc_shape_dV`，`cutlass.Float32`。 [flash_bwd.py 第 637 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L637)

<a id="args-097dd8ca654d15"></a> `FlashAttentionForwardSm100.correction_epilogue`：`tOcO_t2r[None, 0, 0, i].shape`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2963 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2963)

<a id="args-b29f7be95163c7"></a> `FlashAttentionForwardSm100.correction_loop`：`tSrScale_t2r_shape`，`Float32`。 [flash_fwd_sm100.py 第 2604 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2604)

<a id="args-b923046cc1875a"></a> `FlashAttentionForwardSm100.correction_rescale`：`(tOrO_t2r_shape, frg_count)`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2865 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2865)

<a id="args-2386c95cba8084"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOrO_t2r_shape`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2867 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2867)

<a id="args-c84ec5e420980a"></a> `FlashAttentionForwardSm100.softmax_step`：`thr_tmem_load.partition_D(tScS).shape`，`self.qk_acc_dtype`。 [flash_fwd_sm100.py 第 2383 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2383)

<a id="args-c664e7b3d71ed4"></a> `FlashAttentionForwardSm100.softmax_step`：`thr_tmem_store.partition_S(cute.make_identity_tensor(tScP_shape)).shape`，`Float32`。 [flash_fwd_sm100.py 第 2425 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2425)

<a id="args-a7db03856b279f"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：`tOcO_t2r[None, 0, 0, i].shape`，`self.pv_acc_dtype`。 [flash_fwd_sm100_trace.py 第 2305 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2305)

<a id="args-2f6444e04b1958"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`tSrScale_t2r_shape`，`Float32`。 [flash_fwd_sm100_trace.py 第 2024 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2024)

<a id="args-9d9e1c6c879362"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`(tOrO_t2r_shape, frg_count)`，`self.pv_acc_dtype`。 [flash_fwd_sm100_trace.py 第 2205 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2205)

<a id="args-deb304c45b26e7"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tOrO_t2r_shape`，`self.pv_acc_dtype`。 [flash_fwd_sm100_trace.py 第 2207 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2207)

<a id="args-b4c99bcfeb5f6e"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`thr_tmem_load.partition_D(tScS).shape`，`self.qk_acc_dtype`。 [flash_fwd_sm100_trace.py 第 1839 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1839)

<a id="args-00c4fe59a5cc90"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`thr_tmem_store.partition_S(cute.make_identity_tensor(tScP_shape)).shape`，`Float32`。 [flash_fwd_sm100_trace.py 第 1869 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1869)

<a id="args-2adb4b95749982"></a> `FlashAttentionForwardSm80.compute_one_n_block`：`acc_shape_S`，`Float32`。 [flash_fwd.py 第 1110 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L1110)

<a id="args-b5782a7eeaaaba"></a> `FlashAttentionForwardSm80.kernel`：`acc_shape_O`，`Float32`。 [flash_fwd.py 第 855 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L855)

<a id="args-470e9bbbe858b9"></a> `PackGQA.compute_ptr`：`num_ptr_per_thread`，`cutlass.Int64`。 [pack_gqa.py 第 133 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L133)

<a id="args-d4fece117172b9"></a> `apply_score_mod_bwd_inner`：`vec_size`，`cutlass.Int32`。 [softmax.py 第 522 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L522)

<a id="args-99896445e58b73"></a> `apply_score_mod_bwd_inner`：`vec_size`，`qk_acc_dtype`。 [softmax.py 第 520 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L520)

<a id="args-a5ac276256b7e5"></a> `cvt_f16`：`src.shape`，`dtype`。 [utils.py 第 580 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L580)

<a id="args-793839b4cda45a"></a> `fadd_reduce`：`x.shape`，`Float32`。 [utils.py 第 357 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L357)

<a id="args-7fab7a7112cc32"></a> `fmax_reduce`：`x.shape`，`Float32`。 [utils.py 第 293 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L293)

<a id="args-0fc992f2bea918"></a> `predicate_k`：`cute.make_layout((cute.size(tAcA, mode=[0, 1]), cute.size(tAcA, mode=[1]), cute.size(tAcA, mode=[2])), stride=(cute.size(tAcA, mode=[2]), 0, 1))`，`cutlass.Boolean`。 [utils.py 第 407 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L407)

<a id="args-cb8d629b4482e9"></a> `scalar_to_ssa`：`1`，`dtype`。 [utils.py 第 766 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L766)

<a id="args-915c664bac8ed7"></a> `score_mod_batch_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L142)

<a id="args-de18b87a7d31f7"></a> `score_mod_batch_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 144 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L144)

<a id="args-e7424520ce13b8"></a> `score_mod_dual_buffer`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 166 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L166)

<a id="args-d17a1d8e43d6f4"></a> `score_mod_dual_buffer`：`1`，`dtype`。 [score_mod_definitions.py 第 168 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L168)

<a id="args-420740908c8ac5"></a> `score_mod_dual_buffer_vectorized`：`1`，`dtype`。 [score_mod_definitions.py 第 186 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L186)

<a id="args-7437de18af17dd"></a> `score_mod_global_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 213 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L213)

<a id="args-09a5e8a7d3911b"></a> `score_mod_global_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 215 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L215)

<a id="args-5e9178b2577f4d"></a> `score_mod_global_logical_rel_plus_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 303 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L303)

<a id="args-7d3a37765381ba"></a> `score_mod_global_logical_rel_plus_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 305 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L305)

<a id="args-49562660e92f02"></a> `score_mod_global_q_and_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L272)

<a id="args-f86ff86e092372"></a> `score_mod_global_q_and_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 274 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L274)

<a id="args-1e3ec87c890ad2"></a> `score_mod_global_q_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 230 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L230)

<a id="args-0a11ea1b9693e1"></a> `score_mod_global_q_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L232)

<a id="args-87c57c0444d38c"></a> `score_mod_global_rel_plus_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 251 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L251)

<a id="args-d7f3e43f50f881"></a> `score_mod_global_rel_plus_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L253)

<a id="args-7346b2acfa4b70"></a> `score_mod_stress_complex_arithmetic`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 328 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L328)

<a id="args-4c765b738661f2"></a> `score_mod_stress_complex_arithmetic`：`1`，`dtype`。 [score_mod_definitions.py 第 330 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L330)

<a id="args-d053a2327f09b8"></a> `score_mod_stress_conditional_mask`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 353 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L353)

<a id="args-4ec4622520fedb"></a> `score_mod_stress_conditional_mask`：`1`，`dtype`。 [score_mod_definitions.py 第 355 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L355)

<a id="args-2b6df0fbb0bec3"></a> `score_mod_stress_global_offset`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 440 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L440)

<a id="args-94af8dc9349c74"></a> `score_mod_stress_global_offset`：`1`，`dtype`。 [score_mod_definitions.py 第 442 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L442)

<a id="args-883fcc0e69cdfa"></a> `score_mod_stress_multi_buffer`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 388 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L388)

[返回cute.make_fragment 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
