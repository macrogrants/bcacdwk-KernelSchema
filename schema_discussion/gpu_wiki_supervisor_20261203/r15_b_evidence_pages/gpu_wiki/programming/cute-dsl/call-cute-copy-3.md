# cute.copy · 调用时的参数与作用域（3）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8b55d484da0967"></a> `ChunkGlaFwdO.kernel`：`atom=tma_atom_g`，`src=bSG_gG[None, epi_tile_t, 0]`，`dst=bSG_sG[None, g_h.index]`，`tma_bar_ptr=g_h.barrier`。 [fwd_o_sm100.py 第 952 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L952)

<a id="args-7614435a53fa43"></a> `ChunkGlaFwdO.kernel`：`atom=tma_atom_h`，`src=tHgH[None, i_v, 0]`，`dst=tHsH[None, h_h.index]`，`tma_bar_ptr=h_h.barrier`。 [fwd_o_sm100.py 第 959 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L959)

<a id="args-eb6963bae915d5"></a> `ChunkGlaFwdO.kernel`：`atom=tma_atom_q`，`src=bSG_gQ[None, epi_tile_t, 0]`，`dst=bSG_sQ[None, q_h.index]`，`tma_bar_ptr=q_h.barrier`。 [fwd_o_sm100.py 第 945 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L945)

<a id="args-45bb94945d3980"></a> `ChunkGlaFwdO.kernel`：`atom=tma_atom_v`，`src=tVgV[None, i_v, i_t]`，`dst=tVsV[None, v_h.index]`，`tma_bar_ptr=v_h.barrier`。 [fwd_o_sm100.py 第 962 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L962)

<a id="args-ec6c097095811c"></a> `ChunkGlaFwdO.kernel`：`tiled_r2s_o`，`tRS_rO`，`tRS_sO[None, None, None, 0]`。 [fwd_o_sm100.py 第 1320 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1320)

<a id="args-ad6c0c5023a4c5"></a> `ChunkGlaFwdO.kernel`：`tiled_r2t_am`，`tRT_rAM`，`tRT_tAM[None, None, None, None, 0]`。 [fwd_o_sm100.py 第 1291 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1291)

<a id="args-669f7557a1b81e"></a> `ChunkGlaFwdO.kernel`：`tiled_r2t_qg`，`tRT_rQG_bf16`，`tRT_tQG[None, None, None, None, 0]`。 [fwd_o_sm100.py 第 1260 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1260)

<a id="args-b1b85e30473448"></a> `ChunkGlaFwdO.kernel`：`tiled_t2r_acc`，`tTR_tAcc_av[None, None, None, 0]`，`tTR_rAV_fp32`。 [fwd_o_sm100.py 第 1308 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1308)

<a id="args-0a71e38b38ea1b"></a> `ChunkGlaFwdO.kernel`：`tiled_t2r_acc`，`tTR_tAcc_qh[None, None, None, 0]`，`tTR_rQG_fp32`。 [fwd_o_sm100.py 第 1302 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1302)

<a id="args-9f1d988b9f14dc"></a> `ChunkGlaFwdO.kernel`：`tma_atom_o`，`bSG_sO[None, 0]`，`bSG_gO[None, i_t, i_v]`。 [fwd_o_sm100.py 第 1055 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1055)

<a id="args-c786c225d11aae"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_A`，`tAgA[None, 0, tile_idx]`，`tAsA[None, load_A_producer_state.index]`，`tma_bar_ptr=pipeline_load_A.producer_get_barrier(load_A_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2221 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2221)

<a id="args-f270da4a85bfa7"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_dg`，`tDGsDG[None, 0]`，`tDGgDG[None, tile_idx, 0]`。 [chunk_wy_dqkg_sm100.py 第 2781 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2781)

<a id="args-eb62a1988a6be2"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_dh`，`tDHgDH[None, 0, 0]`，`tDHsDH[None, vloop_stage_idx]`，`tma_bar_ptr=bar_tma_dh_ptr + vloop_stage_idx`。 [chunk_wy_dqkg_sm100.py 第 2264 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2264)

<a id="args-cc670c234009a4"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_do`，`tDOgDo[None, tile_idx, 0]`，`tDOsDo[None, vloop_stage_idx]`，`tma_bar_ptr=pipeline_load_do.producer_get_barrier(load_do_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2282 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2282)

<a id="args-8924e0e531fd03"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_dv`，`tDVgDV[None, tile_idx, 0]`，`tDVsDv[None, vloop_stage_idx]`，`tma_bar_ptr=pipeline_load_dv.producer_get_barrier(load_dv_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2301 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2301)

<a id="args-9fafca02f92b63"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_g`，`tGgG[None, tile_idx, 0]`，`tGsG[None, 0]`，`tma_bar_ptr=pipeline_load_g.producer_get_barrier(load_g_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2361 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2361)

<a id="args-68906180def9f3"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_h`，`tHgH[None, 0, 0]`，`tHsH[None, vloop_stage_idx]`，`tma_bar_ptr=bar_tma_h_ptr + vloop_stage_idx`。 [chunk_wy_dqkg_sm100.py 第 2244 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2244)

<a id="args-df508001c68942"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_k`，`tKgK[None, tile_idx, 0]`，`tKsK[None, 0]`，`tma_bar_ptr=pipeline_load_k.producer_get_barrier(load_k_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2378 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2378)

<a id="args-0f5074e141407c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_q`，`tQgQ[None, tile_idx, 0]`，`tQsQ[None, 0]`，`tma_bar_ptr=pipeline_load_q.producer_get_barrier(load_q_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2394 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2394)

<a id="args-878561d28fdce1"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_v`，`tVgV[None, tile_idx, 0]`，`tVsV[None, vloop_stage_idx]`，`tma_bar_ptr=bar_tma_v_ptr + vloop_stage_idx`。 [chunk_wy_dqkg_sm100.py 第 2322 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2322)

<a id="args-50035b9e57f01a"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`tma_atom_vnew`，`tVnewgVnew[None, tile_idx, 0]`，`tVnewsVnew[None, vloop_stage_idx]`，`tma_bar_ptr=pipeline_load_vnew.producer_get_barrier(load_vnew_producer_state)`。 [chunk_wy_dqkg_sm100.py 第 2341 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2341)

<a id="args-64b3fc6cf15e2a"></a> `ColVecLoad.begin`：`thr_copy`，`tVgV[None, m]`，`tVsV[None, m]`，`pred=pred`。 [epi_ops.py 第 444 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L444)

<a id="args-e12a25876d05ab"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`A_tiled_copy`，`tOsAinv`，`tOrAinv_cv`。 [collective_inverse_hmma.py 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L245)

<a id="args-3eca1ed654aa98"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [collective_inverse_hmma.py 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L236)

<a id="args-730e9089f947eb"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`D_tiled_copy`，`tOsDinv`，`tOrDinv_cv`。 [collective_inverse_hmma.py 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L235)

<a id="args-d2c4261eb7c3fb"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`O_tiled_copy`，`tOrO_cv`，`tOsO`。 [collective_inverse_hmma.py 第 250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L250)

<a id="args-23ffbca24ca120"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`A_tiled_copy`，`tOsAinv`，`tOrAinv_cv`。 [collective_inverse_hmma.py 第 345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L345)

<a id="args-9f09600d66fdd1"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [collective_inverse_hmma.py 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L336)

<a id="args-0ed7a7b75562ea"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`D_tiled_copy`，`tOsDinv`，`tOrDinv_cv`。 [collective_inverse_hmma.py 第 335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L335)

<a id="args-1868b58de842d1"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`O_tiled_r2s`，`tOrO_cv`，`tOsO`。 [collective_inverse_hmma.py 第 358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L358)

<a id="args-efd07f31d05386"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`O_tiled_s2r`，`tOsO_s`，`tOrO_red_cv`。 [collective_inverse_hmma.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L366)

<a id="args-e3f5b007b791f9"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`A_tiled_copy`，`tOsAinv`，`tOrAinv_cv`。 [collective_inverse_hmma.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L165)

<a id="args-8925554e09a38b"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [collective_inverse_hmma.py 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L156)

<a id="args-ac75ca7503798d"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`D_tiled_copy`，`tOsDinv[None, None, 0]`，`tOrDinv_cv[None, None, 0]`。 [collective_inverse_hmma.py 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L155)

<a id="args-77d6b9b47baa99"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`O_tiled_copy`，`tOrO_cv[None, None, 0]`，`tOsO[None, None, 0]`。 [collective_inverse_hmma.py 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L171)

<a id="args-1f64f155070687"></a> `CollectiveStoreTma.issue_store`：`tma_atom_o`，`tOsO`，`tOgO`。 [collective_store_tma.py 第 115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L115)

<a id="args-87a0db00eda669"></a> `CollectiveStoreTma.issue_tail_store`：`tma_atom_o`，`tOsO`，`tOgO`，`tma_desc_ptr=tail_generic_ptr`。 [collective_store_tma.py 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L137)

<a id="args-75d4c13a83ed16"></a> `CorrectionRole.epilog`：`tiled_smem_store`，`tSMrO`，`tTMEM_LOADsO_i`。 [correction.py 第 263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L263)

<a id="args-aa2cf727e95c2a"></a> `CorrectionRole.epilog`：`tiled_tmem_load`，`tTMEM_LOADtO_i`，`tTMrO`。 [correction.py 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L240)

<a id="args-a3a4d2721eca69"></a> `CorrectionRole.rescale`：`tiled_tmem_load`，`tTMEM_LOADtO_i`，`tTMrO_i`。 [correction.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L151)

<a id="args-dbe14967a347f1"></a> `CorrectionRole.rescale`：`tiled_tmem_store`，`tTMrO_i`，`tTMEM_STOREtO_i`。 [correction.py 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L157)

<a id="args-9d61092db72568"></a> `CorrectionRole.run`：`tiled_tmem_load_vec`，`tTMEM_LOAD_VECtS0`，`tTMEM_LOAD_VECrS`。 [correction.py 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L378)

<a id="args-10c75415484c0e"></a> `CorrectionRole.run`：`tiled_tmem_load_vec`，`tTMEM_LOAD_VECtS1`，`tTMEM_LOAD_VECrS`。 [correction.py 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L395)

<a id="args-99e7f9a7ac7432"></a> `CpasyncGatherKVManager.load_X`：`self.gmem_tiled_copy_KV`，`mX_cur_copy_ki`，`tXsX_k`，`pred=should_load if const_expr(not self.disable_bitmask) else None`。 [topk_gather_kv.py 第 273 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L273)

<a id="args-34ba2b5c77ef67"></a> `DenseGemmKernel._cpasync_copy_2d`：`tiled_copy`，`tG[None, rest_m, None]`，`tS[None, rest_m, None]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L784)

<a id="args-ebe502531ac3b6"></a> `DenseGemmKernel._cpasync_copy_2d`：`tiled_copy`，`tG[None, rest_m, None]`，`tS[None, rest_m, None]`，`pred=tP[None, rest_m, None]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 777 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L777)

<a id="args-b965e682f61a13"></a> `DenseGemmKernel._scale_copy_2d`：`tiled_copy`，`tG[None, rest_m, None]`，`tS[None, rest_m, None]`，`pred=tP[None, rest_m, None]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L803)

<a id="args-b8df0edecf8a39"></a> `DenseGemmKernel.epilogue`：`simt_atom`，`tTR_rC`，`tTR_gC[None, None, None, subtile_idx]`。 [dense_gemm.py 第 1119 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1119)

<a id="args-e3de64a395ff39"></a> `DenseGemmKernel.epilogue`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [dense_gemm.py 第 1109 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1109)

<a id="args-d76ec12301d437"></a> `DenseGemmKernel.epilogue_tma_store`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [dense_gemm.py 第 1032 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1032)

<a id="args-cfb10ed2886102"></a> `DenseGemmKernel.epilogue_tma_store`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [dense_gemm.py 第 1019 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1019)

<a id="args-584659e12ef591"></a> `DenseGemmKernel.epilogue_tma_store`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, subtile_idx]`。 [dense_gemm.py 第 1042 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1042)

<a id="args-cb87bfe13bd0df"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_A`，`tCsA_p[None, None, 0]`，`tCrA_copy_view[None, None, 0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1342)

<a id="args-abb2d54f9dff48"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_A`，`tCsA_p[None, None, k_block_next]`，`tCrA_copy_view[None, None, k_block_next]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1418)

<a id="args-1e911f6941288d"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_B`，`tCsB_p[None, None, 0]`，`tCrB_copy_view[None, None, 0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1347)

<a id="args-303344d70c5f05"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_B`，`tCsB_p[None, None, k_block_next]`，`tCrB_copy_view[None, None, k_block_next]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1423)

<a id="args-784ed97ea1c9e8"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_SFA`，`tCsSFA_p_filtered[None, None, 0]`，`tCrSFA_copy_view_filtered[None, None, 0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1358)

<a id="args-989d5df5f40317"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_SFA`，`tCsSFA_p_filtered[None, None, k_block_next]`，`tCrSFA_copy_view_filtered[None, None, k_block_next]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1437)

<a id="args-fe88a363b1ec3d"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_SFB`，`tCsSFB_p_filtered[None, None, 0]`，`tCrSFB_copy_view_filtered[None, None, 0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1363)

<a id="args-7fcaffc3ca5d47"></a> `DenseGemmKernel.kernel`：`smem_tiled_copy_SFB`，`tCsSFB_p_filtered[None, None, k_block_next]`，`tCrSFB_copy_view_filtered[None, None, k_block_next]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1442)

<a id="args-5332988788b31e"></a> `DenseGemmKernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, epi_buffer]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1791 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1791)

<a id="args-f10b0aec87dc97"></a> `DenseGemmKernel.kernel`：`tma_atom_a`，`tAgA[None, k_tile_idx]`，`tAsA[None, producer_handle.index]`，`tma_bar_ptr=producer_handle.barrier`，`mcast_mask=a_full_mcast_mask`。 [dense_gemm.py 第 725 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L725)

<a id="args-1c6a32c2ee0475"></a> `DenseGemmKernel.kernel`：`tma_atom_a`，`tAgA[None, producer_handle.count]`，`tAsA[None, producer_handle.index]`，`tma_bar_ptr=producer_handle.barrier`，`mcast_mask=a_full_mcast_mask`。 [dense_gemm.py 第 758 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L758)

<a id="args-ad58921baa7a3a"></a> `DenseGemmKernel.kernel`：`tma_atom_a`，`tAgA_k`，`tAsA_pipe`，`tma_bar_ptr=mainloop_pipeline.producer_get_barrier(mainloop_producer_state)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2078 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2078)

<a id="args-11ee09639bbf19"></a> `DenseGemmKernel.kernel`：`tma_atom_b`，`tBgB[None, k_tile_idx]`，`tBsB[None, producer_handle.index]`，`tma_bar_ptr=producer_handle.barrier`，`mcast_mask=b_full_mcast_mask`。 [dense_gemm.py 第 732 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L732)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
