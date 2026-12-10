# cute.make_tensor · 调用时的参数与作用域（4）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b74f8f37be7df2"></a> `ChunkDeltaRuleFwdH.kernel`：`vnew_chunk_ptr`，`cute.make_layout((self.BV, self.BT), stride=(1, vnew_stride_t))`。 [chunk_delta_h_sm100.py 第 1615 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1615)

<a id="args-a9139e27a00260"></a> `ChunkDeltaRuleMerge.kernel`：`storage.sH.data_ptr()`，`sH_layout`。 [merge.py 第 242 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L242)

<a id="args-681081c7f9e9b3"></a> `ChunkDeltaRuleMerge.kernel`：`storage.sHe.data_ptr()`，`sHe_layout`。 [merge.py 第 241 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L241)

<a id="args-7295c23a9f318f"></a> `ChunkDeltaRuleMerge.kernel`：`storage.sM.data_ptr()`，`sM_layout`。 [merge.py 第 240 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L240)

<a id="args-603cd15d099f58"></a> `ChunkDeltaRulePreScanFused.__call__`：`cu_seqlens_ptr`，`cute.make_layout((S_split + 1,))`。 [pre_scan.py 第 266 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L266)

<a id="args-bfa9094aaec5c4"></a> `ChunkDeltaRulePreScanFused.__call__`：`gk_ptr`，`gk_K_layout`。 [pre_scan.py 第 249 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L249)

<a id="args-ed831752b8bbfa"></a> `ChunkDeltaRulePreScanFused.__call__`：`hm_ptr`，`he_layout`。 [pre_scan.py 第 256 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L256)

<a id="args-d38519f6ccfc35"></a> `ChunkDeltaRulePreScanFused.__call__`：`hm_ptr + V`，`m_layout`。 [pre_scan.py 第 263 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L263)

<a id="args-51cec3c7822ead"></a> `ChunkDeltaRulePreScanFused.__call__`：`k_ptr`，`kt_layout`。 [pre_scan.py 第 231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L231)

<a id="args-da03428fd87f08"></a> `ChunkDeltaRulePreScanFused.__call__`：`u_ptr`，`u_T_layout`。 [pre_scan.py 第 239 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L239)

<a id="args-6aa6b6b1f7ede7"></a> `ChunkDeltaRulePreScanFused.__call__`：`u_ptr`，`u_layout`。 [pre_scan.py 第 243 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L243)

<a id="args-6f875410c8bf11"></a> `ChunkDeltaRulePreScanFused.__call__`：`w_ptr`，`w_layout`。 [pre_scan.py 第 235 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L235)

<a id="args-9efab9b633ef4e"></a> `ChunkDeltaRulePreScanFused.kernel`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [pre_scan.py 第 790 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L790)

<a id="args-5602f288e34ef1"></a> `ChunkDeltaRulePreScanFused.kernel`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.wh_mma_tiler, (1, 1, None))`。 [pre_scan.py 第 807 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L807)

<a id="args-676abbf628911a"></a> `ChunkDeltaRulePreScanFused.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_state_off, dtype=tCrState_fake.element_type)`，`tCrState_fake.layout`。 [pre_scan.py 第 610 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L610)

<a id="args-0f3470e9f3c04d"></a> `ChunkDeltaRulePreScanFused.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_vnew_off, dtype=tCrVnew_fake.element_type)`，`tCrVnew_fake.layout`。 [pre_scan.py 第 621 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L621)

<a id="args-36eced309a9c11"></a> `ChunkDeltaRulePreScanFused.kernel`：`tmem_ptr + self.tmem_kv_off`，`tCtAccKV_fake.layout`。 [pre_scan.py 第 628 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L628)

<a id="args-928c76ddf2018e"></a> `ChunkDeltaRulePreScanFused.kernel`：`tmem_ptr + self.tmem_wh_off`，`tCtAccWH_fake.layout`。 [pre_scan.py 第 617 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L617)

<a id="args-6cb4960d85928e"></a> `ChunkGlaFwdO.__call__`：`A_ptr`，`a_layout`。 [fwd_o_sm100.py 第 350 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L350)

<a id="args-e04818e1ac866a"></a> `ChunkGlaFwdO.__call__`：`chunk_indices_ptr`，`cute.make_layout((total_nt, 2), stride=(2, 1))`。 [fwd_o_sm100.py 第 577 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L577)

<a id="args-a5c7d665538e2b"></a> `ChunkGlaFwdO.__call__`：`cu_seqlens_ptr`，`cute.make_layout((B + 1,))`。 [fwd_o_sm100.py 第 576 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L576)

<a id="args-681b1c396501ad"></a> `ChunkGlaFwdO.__call__`：`g_ptr`，`g_layout`。 [fwd_o_sm100.py 第 311 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L311)

<a id="args-8b0012cd11d4d7"></a> `ChunkGlaFwdO.__call__`：`h_ptr`，`h_T_layout`。 [fwd_o_sm100.py 第 343 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L343)

<a id="args-7f59dfdac9d47e"></a> `ChunkGlaFwdO.__call__`：`o_ptr`，`o_layout`。 [fwd_o_sm100.py 第 318 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L318)

<a id="args-8ff8952f6a6cd8"></a> `ChunkGlaFwdO.__call__`：`q_ptr`，`q_layout`。 [fwd_o_sm100.py 第 304 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L304)

<a id="args-02adb050aa59b4"></a> `ChunkGlaFwdO.__call__`：`v_ptr`，`v_T_layout`。 [fwd_o_sm100.py 第 329 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L329)

<a id="args-ce6123ff9736c0"></a> `ChunkGlaFwdO.kernel`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.qh_mma_tiler, (1, 1, None))`。 [fwd_o_sm100.py 第 1157 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1157)

<a id="args-4ceee9be8d8cc1"></a> `ChunkGlaFwdO.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_am_off, dtype=self.io_dtype)`，`tCrAM.layout`。 [fwd_o_sm100.py 第 772 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L772)

<a id="args-83e8be5881e8f0"></a> `ChunkGlaFwdO.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_qg_off, dtype=self.io_dtype)`，`tCrQG.layout`。 [fwd_o_sm100.py 第 765 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L765)

<a id="args-a4ea727a4efa4d"></a> `ChunkGlaFwdO.kernel`：`o_chunk_ptr`，`cute.make_layout((self.BT, self.BV), stride=(o_stride_bt, 1))`。 [fwd_o_sm100.py 第 1018 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1018)

<a id="args-6e1f8ec32d7132"></a> `ChunkGlaFwdO.kernel`：`tmem_ptr + self.tmem_acc_av_off`，`tCtAcc_fake.layout`。 [fwd_o_sm100.py 第 756 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L756)

<a id="args-0d67e136801bc0"></a> `ChunkGlaFwdO.kernel`：`tmem_ptr + self.tmem_acc_qh_off`，`tCtAcc_fake.layout`。 [fwd_o_sm100.py 第 755 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L755)

<a id="args-cf53bee3492dba"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`A_ptr`，`a_t_layout`。 [chunk_wy_dqkg_sm100.py 第 569 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L569)

<a id="args-6d077ba4d2ed59"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`beta_ptr`，`beta_layout`。 [chunk_wy_dqkg_sm100.py 第 561 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L561)

<a id="args-bfbb4b9c7c2292"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`chunk_indices_ptr`，`cute.make_layout((total_nt, 2), stride=(2, 1))`。 [chunk_wy_dqkg_sm100.py 第 1036 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1036)

<a id="args-9a464ab4e17c30"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`cu_seqlens_ptr`，`cute.make_layout((B + 1,))`。 [chunk_wy_dqkg_sm100.py 第 1035 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1035)

<a id="args-a589885f15ab39"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dA_ptr`，`dA_layout`。 [chunk_wy_dqkg_sm100.py 第 590 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L590)

<a id="args-522e2497e8c54a"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`db_ptr`，`beta_layout`。 [chunk_wy_dqkg_sm100.py 第 583 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L583)

<a id="args-10d9a160104450"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dg_ptr`，`dqk_layout`。 [chunk_wy_dqkg_sm100.py 第 580 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L580)

<a id="args-08650e9e8f08b6"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dh_ptr`，`h_layout`。 [chunk_wy_dqkg_sm100.py 第 600 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L600)

<a id="args-5f60f494b1b74f"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dk_ptr`，`dqk_layout`。 [chunk_wy_dqkg_sm100.py 第 577 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L577)

<a id="args-82905684d63dff"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`do_ptr`，`tv_layout`。 [chunk_wy_dqkg_sm100.py 第 545 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L545)

<a id="args-f542795062e675"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dq_ptr`，`dqk_layout`。 [chunk_wy_dqkg_sm100.py 第 576 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L576)

<a id="args-b56cf88dea6504"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dv2_ptr`，`tv_layout`。 [chunk_wy_dqkg_sm100.py 第 547 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L547)

<a id="args-be4bb6e1a07943"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dv_ptr`，`tv_layout`。 [chunk_wy_dqkg_sm100.py 第 546 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L546)

<a id="args-0bbbcd6247a484"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`g_ptr`，`g_layout`。 [chunk_wy_dqkg_sm100.py 第 554 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L554)

<a id="args-a6bb63dc8e2a4c"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`h_ptr`，`h_layout`。 [chunk_wy_dqkg_sm100.py 第 599 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L599)

<a id="args-a3c4249a7a6673"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`k_ptr`，`qk_layout`。 [chunk_wy_dqkg_sm100.py 第 536 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L536)

<a id="args-643143fe868263"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`q_ptr`，`qk_layout`。 [chunk_wy_dqkg_sm100.py 第 535 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L535)

<a id="args-351e170b6335e9"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`v_new_ptr`，`tv_layout`。 [chunk_wy_dqkg_sm100.py 第 544 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L544)

<a id="args-cecc7d329d48e7"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`v_ptr`，`tv_layout`。 [chunk_wy_dqkg_sm100.py 第 543 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L543)

<a id="args-12b063b1f80904"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(Float32, storage.s_beta.data_ptr().toint(), cute.AddressSpace.smem)`，`cute.make_layout((self.BT,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 1605 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1605)

<a id="args-ad165857854c80"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(Float32, storage.s_db.data_ptr().toint(), cute.AddressSpace.smem)`，`cute.make_layout((self.BT, 2), stride=(1, self.BT))`。 [chunk_wy_dqkg_sm100.py 第 1611 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1611)

<a id="args-372052450d4bb8"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(Float32, storage.s_dgk.data_ptr().toint(), cute.AddressSpace.smem)`，`cute.make_layout((self.BK,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 1615 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1615)

<a id="args-7555b303f4d3fc"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(Float32, storage.s_gn.data_ptr().toint(), cute.AddressSpace.smem)`，`cute.make_layout((self.BK,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 1619 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1619)

<a id="args-a4db9f184dda88"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.recast_ptr(cute.make_ptr(self.io_dtype, storage.buf_v.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128), swizzle_=v_opB_smem.inner, dtype=self.io_dtype)`，`v_opB_smem.outer`。 [chunk_wy_dqkg_sm100.py 第 1460 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1460)

<a id="args-3933768ae379b8"></a> `ColVecLoad.begin`：`smem_tensor.iterator`，`cute.make_layout((ctx.tile_M, ctx.tile_N), stride=self._broadcast_stride())`。 [epi_ops.py 第 446 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L446)

<a id="args-eb07848d3321e0"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`sDinv.iterator`，`cute.make_layout(((cute.size(sDinv, mode=[0]), 2), cute.size(sDinv, mode=[1])), stride=((sDinv.layout.stride[0], 0), sDinv.layout.stride[1]))`。 [collective_inverse_hmma.py 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L96)

<a id="args-10e5ef16143a4a"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`sO.iterator`，`cute.make_layout(((cute.size(sO, mode=[0]), 2), cute.size(sO, mode=[1])), stride=((sO.layout.stride[0], 0), sO.layout.stride[1]))`。 [collective_inverse_hmma.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L103)

<a id="args-03d65bcb5a34a5"></a> `CorrectionRole.rescale`：`tOcO.iterator`，`tOcO_i_layout`。 [correction.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L121)

<a id="args-584f03659656a6"></a> `CorrectionRole.rescale`：`tOtO.iterator`，`tOtO_i_layout`。 [correction.py 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L120)

<a id="args-d5f5b65b92ad7b"></a> `CorrectionRole.rescale`：`tTMEM_LOADtO.iterator + i * corr_tile_size`，`tTMEM_LOADtO.layout`。 [correction.py 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L144)

<a id="args-84e5108a47117e"></a> `CorrectionRole.rescale`：`tTMEM_STOREtO.iterator + i * corr_tile_size`，`tTMEM_STOREtO.layout`。 [correction.py 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L147)

<a id="args-c19a8401c3d3c3"></a> `CorrectionRole.rescale`：`tTMrO_i_.iterator`，`tTMrO_i_layout`。 [correction.py 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L143)

<a id="args-7388e3d17dc813"></a> `CorrectionRole.run`：`tScS.iterator`，`tScS_vec_layout`。 [correction.py 第 312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L312)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
