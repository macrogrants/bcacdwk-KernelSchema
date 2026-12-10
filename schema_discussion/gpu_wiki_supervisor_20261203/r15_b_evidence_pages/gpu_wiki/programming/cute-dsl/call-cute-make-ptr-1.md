# cute.make_ptr · 调用时的参数与作用域（1）

按地址空间与类型构造指针。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b82d8c271142aa"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`sQ.element_type`，`0`，`cute.AddressSpace.tmem`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1002)

<a id="args-9dcecf2d13c553"></a> `ChunkDeltaRuleFwdH.kernel`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [chunk_delta_h_sm100.py 第 1197 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1197)

<a id="args-6442815546e19a"></a> `ChunkDeltaRuleFwdH.kernel`：`self.io_dtype`，`vnew_chunk_raw.toint()`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [chunk_delta_h_sm100.py 第 1605 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1605)

<a id="args-2fa1b500d911b3"></a> `ChunkDeltaRulePreScanFused.kernel`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [pre_scan.py 第 791 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L791)

<a id="args-3805951a909561"></a> `ChunkGlaFwdO.kernel`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [fwd_o_sm100.py 第 1158 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1158)

<a id="args-2f8efdb8372180"></a> `ChunkGlaFwdO.kernel`：`self.io_dtype`，`o_chunk_raw.toint()`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [fwd_o_sm100.py 第 1008 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1008)

<a id="args-757e2f592bdccc"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`Float32`，`storage.s_beta.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1606 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1606)

<a id="args-72d92a47e5ea71"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`Float32`，`storage.s_db.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1612 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1612)

<a id="args-448c5f94b48f52"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`Float32`，`storage.s_dgk.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1616 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1616)

<a id="args-03ab4eed50f8d0"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`Float32`，`storage.s_gn.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1620 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1620)

<a id="args-6a6147cc6ffd74"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.g_dtype`，`storage.buf_g.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1573 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1573)

<a id="args-8b063c50372d0f"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.g_dtype`，`storage.buf_g.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1562 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1562)

<a id="args-84ea8c8e6f3e0a"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sA_ptr_base + a_stage_idx * A_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 2445 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2445)

<a id="args-3c375184a3acf0"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sDh_ptr_base + vloop_stage_idx * vloop_opB_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1716 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1716)

<a id="args-852e4e16167785"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sDo_ptr_base + vloop_stage_idx * vloop_opA_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 2465 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2465)

<a id="args-51e5ae279ee241"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sDv_ptr_base + vloop_stage_idx * vloop_opA_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 2501 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2501)

<a id="args-540e743a3c08c7"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sH_ptr_base + vloop_stage_idx * vloop_opB_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1713 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1713)

<a id="args-6b7303bea05488"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sV_ptr_base + vloop_stage_idx * v_opB_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1749 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1749)

<a id="args-6db2d989a674f3"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`sVnew_ptr_base + vloop_stage_idx * vloop_opA_bytes_per_stage`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 2584 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2584)

<a id="args-6824af6a9fab7c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_A.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1475 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1475)

<a id="args-6526bd1f9771d2"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_dh.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1512 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1512)

<a id="args-62419d1cf20c6a"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_do.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1488 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1488)

<a id="args-19ee7b263d896e"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_dv.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1410 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1410)

<a id="args-42b1a7ed9c07c2"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_dw.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1588 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1588)

<a id="args-574fa9aa608661"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_dw.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1423 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1423)

<a id="args-38c3b6e81c5208"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_h.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1504 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1504)

<a id="args-8a41a05dd86988"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_k.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1587 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1587)

<a id="args-e887de2935563d"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_k.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1520 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1520)

<a id="args-7ec09fb3896045"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_q.data_ptr().toint()`，`cute.AddressSpace.smem`。 [chunk_wy_dqkg_sm100.py 第 1602 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1602)

<a id="args-61a23705bb906c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_q.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1541 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1541)

<a id="args-2b10472027dc59"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_v.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1462 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1462)

<a id="args-dc229843599c64"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`storage.buf_vnew.data_ptr().toint()`，`cute.AddressSpace.smem`，`assumed_align=128`。 [chunk_wy_dqkg_sm100.py 第 1496 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1496)

<a id="args-6d6f8624e1c842"></a> `CpasyncGatherKVManager.load_X`：`mX.element_type`，`x_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [topk_gather_kv.py 第 262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L262)

<a id="args-55abf7296b4cfa"></a> `FlashAttentionBackwardPostprocess.kernel`：`dtype=mdQaccum_cur.element_type`，`value=mdQaccum_cur.iterator.toint()`，`mem_space=mdQaccum_cur.iterator.memspace`，`assumed_align=mdQaccum.iterator.alignment`。 [flash_bwd_postprocess.py 第 362 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L362)

<a id="args-c13f552ff17936"></a> `FlashAttentionBackwardSm100.kernel`：`Float32`，`0`，`mem_space=cute.AddressSpace.tmem`，`assumed_align=16`。 [flash_bwd_sm100.py 第 1363 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1363)

<a id="args-325465c148231f"></a> `FlashAttentionForwardCombine.load_O_partial`：`tOsO_partial.element_type`，`tOrOptr[m]`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [flash_fwd_combine.py 第 684 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L684)

<a id="args-a31247db252d90"></a> `FlashAttentionForwardSm100.correction_loop`：`mLSE_cur.element_type`，`lse_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=4`。 [flash_fwd_sm100.py 第 2661 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2661)

<a id="args-2a9988bfd99b3e"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`paged_kv_manager.mK_paged.element_type`，`x_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [flash_fwd_mla_sm100.py 第 1807 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1807)

<a id="args-c72bb34123a3ad"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`：`self.acc_dtype`，`0`，`cute.AddressSpace.smem`。 [kda_fully_fused_sm100_wip.py 第 4630 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4630)

<a id="args-6efa193ebe911a"></a> `KDAChunkwise.tmem_load_and_partition_kk`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [kda_fully_fused_sm100_wip.py 第 4388 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4388)

<a id="args-cd508e5a7576ef"></a> `KDAChunkwise.tmem_load_and_partition_qk`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [kda_fully_fused_sm100_wip.py 第 4428 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4428)

<a id="args-a019592f4b06d6"></a> `KDAChunkwise.tmem_load_kv16`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [kda_fully_fused_sm100_wip.py 第 4211 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4211)

<a id="args-b0fe62c84d2228"></a> `KDAChunkwise.tmem_load_partition_kv`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [kda_fully_fused_sm100_wip.py 第 4330 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4330)

<a id="args-f51dc7705e6e95"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`：`self.acc_dtype`，`0`，`cute.AddressSpace.smem`。 [linear_attn_sm100.py 第 1822 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1822)

<a id="args-9747a7945c2b89"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [linear_attn_sm100.py 第 1653 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1653)

<a id="args-420e08be52af76"></a> `LinearAttentionChunkwise.tmem_load_kv16`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [linear_attn_sm100.py 第 1448 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1448)

<a id="args-441e4a08267a1e"></a> `LinearAttentionChunkwise.tmem_load_partition_kv`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [linear_attn_sm100.py 第 1560 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1560)

<a id="args-0c4d82cd3db67d"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`：`self.acc_dtype`，`0`，`cute.AddressSpace.smem`。 [lightning_attn_sm100.py 第 2502 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2502)

<a id="args-d25cfb378ce3d2"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.io_dtype`，`o_chunk_raw.toint()`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [lightning_attn_sm100.py 第 2085 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2085)

<a id="args-6e30c928436daa"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [lightning_attn_sm100.py 第 2349 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2349)

<a id="args-674a57954ef1ce"></a> `LinearAttentionChunkwiseDecay.tmem_load_partition_kv`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [lightning_attn_sm100.py 第 2267 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2267)

<a id="args-0d95e6c72c2120"></a> `PackGQA.load_Q`：`mQ.element_type`，`q_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [pack_gqa.py 第 167 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L167)

<a id="args-33345d775118ca"></a> `PackGQA.store_LSE`：`mLSE.element_type`，`lse_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=4`。 [pack_gqa.py 第 213 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L213)

<a id="args-0b078474c9a1a6"></a> `PackGQA.store_O`：`mO.element_type`，`o_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [pack_gqa.py 第 246 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L246)

<a id="args-0d39604d013f5d"></a> `PagedKVManager.load_KV`：`self.mK_paged.element_type`，`x_ptr_i64`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [paged_kv.py 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L242)

<a id="args-46038304e871e3"></a> `SSDKernel.pre_intra_tmem_load_and_partition_q`：`self.io_dtype`，`0`，`cute.AddressSpace.smem`。 [ssd_kernel.py 第 3885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3885)

<a id="args-87a12905eebf11"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`Int64`，`smem_out_ptrs.iterator.toint() + local_m * 8`，`cute.AddressSpace.smem`。 [grouped_gemm_masked_blackwell.py 第 1998 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1998)

<a id="args-010f9062010858"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.acc_dtype`，`smem_topk.iterator.toint() + topk_smem_offset`，`cute.AddressSpace.smem`。 [grouped_gemm_masked_blackwell.py 第 1946 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1946)

<a id="args-f5186fc601c9cb"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.c_dtype`，`out_ptr + n_idx * c_dtype_bytes`，`cute.AddressSpace.gmem`，`assumed_align=16`。 [grouped_gemm_masked_blackwell.py 第 2016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2016)

<a id="args-5a9eac525fa32b"></a> `_Kernel.kernel`：`Float32`，`0`，`cute.AddressSpace.smem`。 [test_ptx_umma_masked.py 第 213 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L213)

<a id="args-6ceaa2e0e76ec5"></a> `domain_offset_aligned`：`tensor.element_type`，`elem_pointer(tensor, coord).toint()`，`tensor.memspace`，`assumed_align=tensor.iterator.alignment`。 [utils.py 第 195 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L195)

<a id="args-e6d446caa5a7b9"></a> `smem_load_bf16x8_sw128`：`BFloat16`，`(raw_ptr + elem_off).toint()`，`cute.AddressSpace.smem`，`assumed_align=16`。 [chunk_wy_dqkg_sm100.py 第 132 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L132)

<a id="args-88d9a8c0da832d"></a> `smem_load_f32x4_sw128`：`Float32`，`(raw_ptr + elem_offset).toint()`，`cute.AddressSpace.smem`，`assumed_align=16`。 [chunk_wy_dqkg_sm100.py 第 199 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L199)

<a id="args-4631481c4e2c3c"></a> `smem_store_bf16x8_sw128`：`BFloat16`，`(raw_ptr + elem_off).toint()`，`cute.AddressSpace.smem`，`assumed_align=16`。 [chunk_wy_dqkg_sm100.py 第 164 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L164)

<a id="args-ccc4803d4aa066"></a> `smem_store_f32x4_sw128`：`Float32`，`(raw_ptr + elem_offset).toint()`，`cute.AddressSpace.smem`，`assumed_align=16`。 [chunk_wy_dqkg_sm100.py 第 224 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L224)

[返回cute.make_ptr 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
