# cute.rank · 调用时的参数与作用域（1）

取得所选层级的 mode 数。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-346eef4d0cc1d5"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`：`K.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L238)

<a id="args-f32a4fd02cfaf5"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`：`Q.layout`。 [sm100_hd256_2cta_fmha_backward.py 第 237 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L237)

<a id="args-511f7af447afb6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`bSG_gC`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2572)

<a id="args-dd052829428ad8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tTR_tAcc`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2571)

<a id="args-8aed1b570489dc"></a> `ColVecLoad.begin`：`tDsV`。 [epi_ops.py 第 454 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L454)

<a id="args-d01aae10cc4cd5"></a> `CrossEntropy.kernel`：`mTargetLogit.shape`。 [cross_entropy.py 第 190 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L190)

<a id="args-4afa9f8f4212de"></a> `DenseGemmKernel._thrfrg_SFA`：`sfa_tensor`。 [dense_blockscaled_gemm_sm120_b12x.py 第 567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L567)

<a id="args-0865a85665dbc3"></a> `DenseGemmKernel._thrfrg_SFB`：`sfb_tensor`。 [dense_blockscaled_gemm_sm120_b12x.py 第 602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L602)

<a id="args-a7e51744f41e8d"></a> `DenseGemmKernel.epilogue`：`tTR_gC`。 [dense_gemm.py 第 1098 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1098)

<a id="args-c7210aac653e37"></a> `DenseGemmKernel.epilogue`：`tTR_tAcc`。 [dense_gemm.py 第 1080 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1080)

<a id="args-fd9663779f93fe"></a> `DenseGemmKernel.epilogue_tma_store`：`bSG_gC`。 [dense_gemm.py 第 1000 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1000)

<a id="args-7db9e2aae96459"></a> `DenseGemmKernel.epilogue_tma_store`：`tTR_tAcc`。 [dense_gemm.py 第 977 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L977)

<a id="args-df759b4052b689"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mK.shape`。 [_dkdv_d512_sm90.py 第 424 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L424)

<a id="args-cf81622d18e6d2"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mLSE.shape`。 [_dkdv_d512_sm90.py 第 339 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L339)

<a id="args-771e7e4d16fd82"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__._qkv_transpose`：`t.shape`。 [_dkdv_d512_sm90.py 第 332 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L332)

<a id="args-01cfc82f83f569"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mK.shape`。 [_dkdv_d384_sm90.py 第 580 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L580)

<a id="args-efcb0573abda32"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mLSE.shape`。 [_dkdv_d384_sm90.py 第 434 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L434)

<a id="args-eee21a8a3d939d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__._qkv_transpose`：`t.shape`。 [_dkdv_d384_sm90.py 第 427 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L427)

<a id="args-7cb00955c07798"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mLSE.shape`。 [_dq_d512_sm90.py 第 348 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L348)

<a id="args-13456bb0929c90"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`mQ.shape`。 [_dq_d512_sm90.py 第 435 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L435)

<a id="args-fb7b994d9f3bb6"></a> `FFPAAttnBwdDQSm90SplitD.__call__._qkv_transpose`：`t.shape`。 [_dq_d512_sm90.py 第 343 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L343)

<a id="args-84e85d5f69ee80"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mLSE.shape`。 [_dq_d384_sm90.py 第 390 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L390)

<a id="args-631272cc73e33e"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`mQ.shape`。 [_dq_d384_sm90.py 第 510 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L510)

<a id="args-a631760446b4e8"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__._qkv_transpose`：`t.shape`。 [_dq_d384_sm90.py 第 385 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L385)

<a id="args-30e20d274acc66"></a> `FFPAAttnBwdPreprocess.kernel`：`mO_cur`。 [_bwd_preprocess.py 第 264 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L264)

<a id="args-627fe852ccbbe9"></a> `FlashAttentionBackwardPreprocess.kernel`：`mO_cur`。 [flash_bwd_preprocess.py 第 256 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L256)

<a id="args-0cb322141221e7"></a> `FlashAttentionBackwardSm80.kernel`：`mQ`。 [flash_bwd.py 第 735 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L735)

<a id="args-1e4239b22f6f65"></a> `FlashAttentionBackwardSm80.kernel`：`mdO`。 [flash_bwd.py 第 736 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L736)

<a id="args-bfe142a1a1792b"></a> `FlashAttentionBackwardSm90.__call__`：`mLSE.shape`。 [flash_bwd_sm90.py 第 396 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L396)

<a id="args-dd908215881388"></a> `FlashAttentionBackwardSm90.__call__`：`mdK.shape`。 [flash_bwd_sm90.py 第 393 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L393)

<a id="args-4c674c92b28fd6"></a> `FlashAttentionBackwardSm90.__call__._qkv_transpose`：`t.shape`。 [flash_bwd_sm90.py 第 386 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L386)

<a id="args-1f8763e183f331"></a> `FlashAttentionMLAForwardSm100.load_inner`：`tXsX`。 [flash_fwd_mla_sm100.py 第 2143 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2143)

<a id="args-dc4653316c4816"></a> `FlashAttentionSparseMLABackwardSm100.broadcast_tensor_nm_view`：`sX`。 [flash_bwd_mla_sm100.py 第 1956 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1956)

<a id="args-2d4df613068896"></a> `FlashAttentionSparseMLABackwardSm100.load_inner`：`tXsX`。 [flash_bwd_mla_sm100.py 第 1484 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1484)

<a id="args-5a1db348bb77dd"></a> `GemmSm100.kernel`：`tTR_tAcc`。 [gemm_sm100.py 第 1628 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1628)

<a id="args-0910b0e6487e79"></a> `GroupedQueryAttentionDecode.gemm_view_bsh`：`t_bsh`。 [gqa_decode.py 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L182)

<a id="args-4ffee9b217b949"></a> `GroupedQueryAttentionDecode.gqa_pack`：`t_bshd`。 [gqa_decode.py 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L156)

<a id="args-cdda89d930913b"></a> `GroupedQueryAttentionDecode.launch_reduction.reverse`：`t`。 [gqa_decode.py 第 1835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1835)

<a id="args-8630ebc0e10c89"></a> `PersistentDenseGemmKernel.epilogue`：`tTR_gC`。 [dense_gemm_persistent_prefetch.py 第 1306 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1306)

<a id="args-4f9d62e9157e1f"></a> `PersistentDenseGemmKernel.epilogue`：`tTR_tAcc`。 [dense_gemm_persistent_prefetch.py 第 1305 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1305)

<a id="args-00353a431a7ff5"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`bSG_gC`。 [dense_gemm_persistent_prefetch.py 第 1186 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1186)

<a id="args-a2d20911e9248e"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tTR_tAcc`。 [dense_gemm_persistent_prefetch.py 第 1185 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1185)

<a id="args-76f1f53427c291"></a> `PersistentDenseGemmKernel.kernel`：`bSG_gC`。 [gemm_allreduce_two_shot.py 第 1251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1251)

<a id="args-d9a3a013dd188e"></a> `PersistentDenseGemmKernel.kernel`：`tTR_gC`。 [gemm_allreduce_two_shot.py 第 1253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1253)

<a id="args-d815ad81ef6814"></a> `PersistentDenseGemmKernel.kernel`：`tTR_tAcc`。 [gemm_allreduce_two_shot.py 第 1249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1249)

<a id="args-d1e6a81ff683b1"></a> `RMSNorm.__call__`：`mT`。 [rmsnorm.py 第 129 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L129)

<a id="args-03bca91fbb6435"></a> `RMSNorm.__call__`：`mX`。 [rmsnorm.py 第 134 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L134)

<a id="args-e7ebc7cd7470af"></a> `ReductionBase._get_reduction_buffer_layout`：`tv_layout.shape[0]`。 [reduction_base.py 第 56 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L56)

<a id="args-32de7a18d5ce88"></a> `RotaryKernel.__call__`：`mX`。 [rotary.py 第 101 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L101)

<a id="args-54f758cf1af404"></a> `SSDKernel.tma_partition_with_shape`：`shape`。 [ssd_kernel.py 第 3721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3721)

<a id="args-b09e783ef94154"></a> `SSDKernel.tma_partition_with_shape`：`tma_tensor_delta`。 [ssd_kernel.py 第 3712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3712)

<a id="args-9be007e0ba2144"></a> `SeqlenInfo.offset_batch`：`mT`。 [seqlen_info.py 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L57)

<a id="args-730745272f7375"></a> `SeqlenInfo.offset_batch`：`mT.shape[0]`。 [seqlen_info.py 第 61 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L61)

<a id="args-42218e56d43c1a"></a> `SeqlenInfoQK.offset_batch_K`：`mK`。 [seqlen_info.py 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L198)

<a id="args-8333b7251d9296"></a> `SeqlenInfoQK.offset_batch_Q`：`mQ`。 [seqlen_info.py 第 158 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L158)

<a id="args-25ccbe830559de"></a> `SeqlenInfoQK.offset_batch_Q`：`mQ.shape[0]`。 [seqlen_info.py 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L162)

<a id="args-29acc98127b1d8"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tTR_tAcc`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2034 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2034)

<a id="args-550866a7ad984e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`bSG_gC`。 [dense_blockscaled_gemm_sm100.py 第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1422)

<a id="args-e0eff67bd87fa0"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tTR_tAcc`。 [dense_blockscaled_gemm_sm100.py 第 1421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1421)

<a id="args-1e3dc4c53f1e25"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`：`part1`。 [dense_blockscaled_gemm_sm103.py 第 2471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2471)

<a id="args-d24a840ddea0db"></a> `VarlenManager.offset_batch_A`：`mA_mkl`。 [varlen_utils.py 第 97 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L97)

<a id="args-5fb87f31884b16"></a> `VarlenManager.offset_batch_B`：`mB_nkl`。 [varlen_utils.py 第 160 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L160)

<a id="args-6785ec65f3e2fa"></a> `VarlenManager.offset_batch_epi`：`mD_mnl`。 [varlen_utils.py 第 181 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L181)

<a id="args-523a6e7920781a"></a> `VecLoad.begin`：`tDsV`。 [epi_ops.py 第 373 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L373)

<a id="args-3b91d02ac932a9"></a> `VecLoad.begin_loop`：`tDsV`。 [epi_ops.py 第 388 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L388)

[返回cute.rank 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
