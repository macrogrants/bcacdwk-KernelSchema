# CuTe DSL 的视图、stage 与分发 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[具名 API 的实参](#category-6317310cf) · [BLACKWELL 算法的实际操作数](#category-9a9112e5e) · [PORTABLE 算法的实际操作数](#category-48e870b2a) · [SM100 算法的实际操作数](#category-14ced4b88) · [SM120 算法的实际操作数](#category-9ceb6c40e) · [SM80 算法的实际操作数](#category-1cf5fd1de) · [SM90 算法的实际操作数](#category-7d38859d0)

<a id="category-6317310cf"></a>

## 具名 API 的实参

- [a_pipeline.consumer_release](call-a-pipeline-consumer-release.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_consumer`

- [a_pipeline.consumer_wait](call-a-pipeline-consumer-wait.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_consumer`

- [a_pipeline.producer_acquire](call-a-pipeline-producer-acquire.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_producer`

- [a_pipeline.producer_commit](call-a-pipeline-producer-commit.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_producer`

- [a_prefetch_pipeline.consumer_release](call-a-prefetch-pipeline-consumer-release.md)　`GemmSm100.kernel：a_prefetch_consumer_state … gather_k_get_tma_copy_fn.prefetch_from_smem_fn：a_prefetch_cons`

- [a_prefetch_pipeline.consumer_wait](call-a-prefetch-pipeline-consumer-wait.md)　`GemmSm100.kernel：a_prefetch_consumer_state … gather_k_get_tma_copy_fn.prefetch_from_smem_fn：a_prefetch_cons`

- [a_prefetch_pipeline.producer_acquire](call-a-prefetch-pipeline-producer-acquire.md)　`GemmSm100.kernel：a_prefetch_producer_state`

- [a_prefetch_pipeline.producer_commit](call-a-prefetch-pipeline-producer-commit.md)　`GemmSm100.kernel：a_prefetch_producer_state`

- [a_sync_transform_pipeline.consumer_release](call-a-sync-transform-pipeline-consumer-release.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_sync_tra`

- [a_sync_transform_pipeline.consumer_wait](call-a-sync-transform-pipeline-consumer-wait.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_sync_tra`

- [a_sync_transform_pipeline.producer_commit](call-a-sync-transform-pipeline-producer-commit.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：a_sync_tra`

- [ab_pipeline.consumer_release](call-ab-pipeline-consumer-release.md)　`GemmSm100.mma：ab_consumer_state … kernel：ab_consumer_state`

- [ab_pipeline.consumer_wait](call-ab-pipeline-consumer-wait.md)　`GemmSm100.mma：ab_consumer_state，peek_ab_full_status … kernel：ab_consumer_state`

- [ab_pipeline.producer_acquire](call-ab-pipeline-producer-acquire.md)　`GemmSm100.load_AB_gather_A：ab_producer_state，peek_ab_empty_s … kernel：ab_producer_state`

- [ab_pipeline.producer_commit](call-ab-pipeline-producer-commit.md)　`GemmSm100.load_AB_tma_gather：ab_producer_state`

- [acc_pipeline.consumer_release](call-acc-pipeline-consumer-release.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：acc_consum … kernel：acc_consumer_state`

- [acc_pipeline.consumer_wait](call-acc-pipeline-consumer-wait.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：acc_consum … kernel：acc_consumer_state`

- [acc_pipeline.producer_acquire](call-acc-pipeline-producer-acquire.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：acc_produc … kernel：acc_producer_state`

- [acc_pipeline.producer_commit](call-acc-pipeline-producer-commit.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：acc_produc … kernel：acc_producer_state`

- [alpha_pipeline.consumer_release](call-alpha-pipeline-consumer-release.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：alpha_consumer_s … _FullyFusedDeltaRuleSm90.run_aux_loop_body：alpha_consumer_stat`

- [alpha_pipeline.consumer_wait](call-alpha-pipeline-consumer-wait.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：alpha_consumer_s … _FullyFusedDeltaRuleSm90.run_aux_loop_body：alpha_consumer_stat`

- [alpha_pipeline.producer_acquire](call-alpha-pipeline-producer-acquire.md)　`CPDeltaRuleMNPrecomputeSm90.run_load_alpha_role：alpha_producer … _FullyFusedDeltaRuleSm90.run_load_alpha_role：alpha_producer_st`

- [alpha_pipeline.producer_commit](call-alpha-pipeline-producer-commit.md)　`CPDeltaRuleMNPrecomputeSm90.run_load_alpha_role：alpha_producer … _FullyFusedDeltaRuleSm90.run_load_alpha_role：alpha_producer_st`

- [b_pipeline.consumer_release](call-b-pipeline-consumer-release.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：b_consumer … SSDKernel._warp_pre_inter：b_consumer_state，pipeline.Pipeline`

- [b_pipeline.consumer_wait](call-b-pipeline-consumer-wait.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：b_consumer … SSDKernel._warp_pre_inter：b_consumer_state，peek_b_full_statu`

- [b_pipeline.producer_acquire](call-b-pipeline-producer-acquire.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：b_producer … SSDKernel._warp_tma_b_c：b_producer_state，peek_b_empty_status`

- [beta_pipeline.consumer_release](call-beta-pipeline-consumer-release.md)　`CPDeltaRuleTPrecomputeSm90.kernel：beta_consumer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：beta_consumer_state`

- [beta_pipeline.consumer_wait](call-beta-pipeline-consumer-wait.md)　`CPDeltaRuleTPrecomputeSm90.kernel：beta_consumer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：beta_consumer_state`

- [beta_pipeline.producer_acquire](call-beta-pipeline-producer-acquire.md)　`CPDeltaRuleTPrecomputeSm90.load_beta_tile：beta_producer_state … _FullyFusedDeltaRuleSm90.run_load_beta_role：beta_producer_stat`

- [beta_pipeline.producer_commit](call-beta-pipeline-producer-commit.md)　`CPDeltaRuleTPrecomputeSm90.load_beta_tile：beta_producer_state … _FullyFusedDeltaRuleSm90.run_load_beta_role：beta_producer_stat`

- [c_pipeline.consumer_release](call-c-pipeline-consumer-release.md)　`SSDKernel._warp_mma_inter：c_consumer_state … SSDKernel._warp_mma_intra：c_consumer_state`

- [c_pipeline.consumer_wait](call-c-pipeline-consumer-wait.md)　`SSDKernel._warp_mma_inter：c_consumer_state … SSDKernel._warp_mma_intra：c_consumer_state，peek_c_full_statu`

- [c_pipeline.producer_acquire](call-c-pipeline-producer-acquire.md)　`调用未传显式数据参数 … SSDKernel._warp_tma_b_c：c_producer_state，peek_c_empty_status`

- [c_pipeline.producer_commit](call-c-pipeline-producer-commit.md)　`调用未传显式数据参数`

- [clc_pipeline.consumer_release](call-clc-pipeline-consumer-release.md)　`dKGemmKernel.kernel：clc_consumer_state`

- [clc_pipeline.consumer_wait](call-clc-pipeline-consumer-wait.md)　`dKGemmKernel.kernel：clc_consumer_state`

- [clc_pipeline.producer_acquire](call-clc-pipeline-producer-acquire.md)　`dKGemmKernel.kernel：clc_producer_state`

- [common_params.load_k_pipeline.producer_acquire](call-common-params-load-k-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_ti`

- [common_params.load_pt_pipeline.consumer_release](call-common-params-load-pt-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_ti`

- [common_params.load_pt_pipeline.consumer_wait](call-common-params-load-pt-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_t`

- [common_params.load_q_pipeline.producer_acquire](call-common-params-load-q-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_t`

- [common_params.load_v_pipeline.producer_acquire](call-common-params-load-v-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v_one_k_til`

- [common_params.mma_o_pipeline.consumer_release](call-common-params-mma-o-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.epilogue：mma_o_co … BlackwellMultiHeadLatentAttentionForwardFP8.rescale：mma_o_cons`

- [common_params.mma_o_pipeline.consumer_wait](call-common-params-mma-o-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.epilogue：mma_o_co … BlackwellMultiHeadLatentAttentionForwardFP8.rescale：mma_o_cons`

- [common_params.p_cor_pipeline.consumer_release](call-common-params-p-cor-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_fact … BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_facto`

- [common_params.p_cor_pipeline.consumer_wait](call-common-params-p-cor-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_fact … BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_facto`

- [common_params.p_cor_pipeline.producer_acquire](call-common-params-p-cor-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.compute：p_cor_pro … BlackwellMultiHeadLatentAttentionForwardFP8.softmax_advance_to_n`

- [common_params.p_cor_pipeline.producer_commit](call-common-params-p-cor-pipeline-producer-commit.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_meta … BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metad`

- [cpasync.create_tma_multicast_mask](call-cpasync-create-tma-multicast-mask.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：cluster_la … kernel：cluster_layout_vmnk，block_in_cluster_coord_vmnk，mca`

- [cpasync.make_tiled_tma_atom（1）](call-cpasync-make-tiled-tma-atom-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__：tm … FlashAttentionBackwardSm90.__call__：cpasync.CopyBulkTensorTile`

- [cpasync.make_tiled_tma_atom（2）](call-cpasync-make-tiled-tma-atom-2.md)　`FlashAttentionBackwardSm90.__call__：cpasync.CopyBulkTensorTile … make_packgqa_tiled_tma_atom：op，gmem_tensor，smem_layout，(`

- [cpasync.prefetch_descriptor（1）](call-cpasync-prefetch-descriptor-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd：tm … FFPAAttnBwdDQSm90SplitD.kernel：atom`

- [cpasync.prefetch_descriptor（2）](call-cpasync-prefetch-descriptor-2.md)　`FFPAAttnBwdDQSm90SplitDD384.kernel：atom … Sm103BlockScaledPersistentDenseGemmKernel.kernel：tma_atom_a`

- [cpasync.prefetch_descriptor（3）](call-cpasync-prefetch-descriptor-3.md)　`Sm103BlockScaledPersistentDenseGemmKernel.kernel：tma_atom_b … kernel：tma_atom_c`

- [cpasync.tma_partition（1）](call-cpasync-tma-partition-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue：TMA … MLALoaderRole._setup_tma_partitions：TMA 或 CTA 坐标为 qk_params.tm`

- [cpasync.tma_partition（2）](call-cpasync-tma-partition-2.md)　`MLALoaderRole._setup_tma_partitions：TMA 或 CTA 坐标为 qk_params.tm … tma_get_copy_fn：TMA 或 CTA 坐标为 atom，CTA 布局或分片为 cta_coord，其余操`

- [cute.append（1）](call-cute-append-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__：a_ … KDAChunkwise.mma_partition_c：acc_shape，acc_stages`

- [cute.append（2）](call-cute-append-2.md)　`LinearAttentionChunkwise._plan_tmem_offsets：acc_shape_kv，1 … make_smem_layout：shape，num_stages`

- [cute.append（3）](call-cute-append-3.md)　`make_smem_layout：shape，stage … tile_atom_to_shape_SF_strided：sf_layout，cute.make_layout(sha`

- [cute.arch.barrier（1）](call-cute-arch-barrier-1.md)　`调用未传显式数据参数 … FFPAAttnBwdDQSm90SplitDD384.mma_wg2：barrier_id=int(NamedBarrie`

- [cute.arch.barrier（2）](call-cute-arch-barrier-2.md)　`FFPAAttnBwdDQSm90SplitDD384.mma_wg2：barrier_id=int(NamedBarrie … _store_one_dQaccum_sm90：barrier_id=int(NamedBarrierBwd.dQFullW`

- [cute.arch.block_idx](call-cute-arch-block-idx.md)　`调用未传显式数据参数`

- [cute.arch.cp_async_bulk_commit_group](call-cute-arch-cp-async-bulk-commit-group.md)　`调用未传显式数据参数`

- [cute.arch.cp_async_bulk_wait_group](call-cute-arch-cp-async-bulk-wait-group.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue：0 … _store_one_dQaccum_sm90：num_mma_warp_groups - 1 - warp_group_i`

- [cute.arch.cp_async_commit_group](call-cute-arch-cp-async-commit-group.md)　`调用未传显式数据参数`

- [cute.arch.cp_async_wait_group](call-cute-arch-cp-async-wait-group.md)　`AddRMSNormFP4QuantKernel.kernel：0 … sgemm_kernel：smem_pipe_depth - 2`

- [cute.arch.elect_one](call-cute-arch-elect-one.md)　`调用未传显式数据参数`

- [cute.arch.grid_dim](call-cute-arch-grid-dim.md)　`调用未传显式数据参数`

- [cute.arch.make_warp_uniform（1）](call-cute-arch-make-warp-uniform-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：cute.arch.block_idx_in_ … FFPAAttnFwdSm90SplitD.producer：cute.arch.warp_idx()`

- [cute.arch.make_warp_uniform（2）](call-cute-arch-make-warp-uniform-2.md)　`FlashAttentionBackwardSm100.compute_loop：cute.arch.block_idx_i … LinearAttentionChunkwise.kernel：cute.arch.warp_idx()`

- [cute.arch.make_warp_uniform（3）](call-cute-arch-make-warp-uniform-3.md)　`LinearAttentionChunkwiseDecay.kernel：cute.arch.warp_idx() … gemm_ptx_precomputed：acc_tmem_addr`

- [cute.arch.make_warp_uniform（4）](call-cute-arch-make-warp-uniform-4.md)　`gemm_ptx_precomputed：smem_desc_start_a … softmax_block_sparse_sm100：cute.arch.warp_idx()`

- [cute.arch.mbarrier_arrive](call-cute-arch-mbarrier-arrive.md)　`BlackwellFusedMultiHeadAttentionForward.kernel：tmem_dealloc_mb … Sm100BlockScaledPersistentDenseGemmKernel.kernel：tmem_dealloc_`

- [cute.arch.mbarrier_init](call-cute-arch-mbarrier-init.md)　`AddRMSNormFP4QuantKernel.kernel：mbar_ptr，1 … kernel：acc_mbar_ptr，1`

- [cute.arch.mbarrier_wait](call-cute-arch-mbarrier-wait.md)　`ChunkDeltaRuleFwdH.kernel：sched_consumed_mbar_base，consumed_ … online_softmax_reduce：mbar_ptr，phase=phase if phase is not N`

- [cute.arch.setmaxregister_decrease](call-cute-arch-setmaxregister-decrease.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：self.load_register_requ … dQdQvGemmKernel.kernel：self.num_regs_other`

- [cute.arch.setmaxregister_increase](call-cute-arch-setmaxregister-increase.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：self.mma_register_requi … dQdQvGemmKernel.kernel：self.num_regs_epi`

- [cute.arch.shuffle_sync_bfly（1）](call-cute-arch-shuffle-sync-bfly-1.md)　`RowVecReduce.end_loop：tDrReduce_n[n]，offset=cute.crd2idx((re … gdn_verify_kernel_mtp：o6，offset=offset，mask=-1，mask_and_`

- [cute.arch.shuffle_sync_bfly（2）](call-cute-arch-shuffle-sync-bfly-2.md)　`gdn_verify_kernel_mtp：o7，offset=offset，mask=-1，mask_and_ … warp_reduction：val，offset=offset，mask=-1，mask_and_clamp=`

- [cute.arch.sync_threads](call-cute-arch-sync-threads.md)　`调用未传显式数据参数`

- [cute.arch.sync_warp](call-cute-arch-sync-warp.md)　`调用未传显式数据参数`

- [cute.arch.thread_idx](call-cute-arch-thread-idx.md)　`调用未传显式数据参数`

- [cute.arch.warp_idx](call-cute-arch-warp-idx.md)　`调用未传显式数据参数`

- [cute.autovec_copy（1）](call-cute-autovec-copy-1.md)　`AddRMSNormFP4QuantKernel.kernel：tRsR，tRrR … QKRMSNormKernel.kernel：tXsX，tXrX`

- [cute.autovec_copy（2）](call-cute-autovec-copy-2.md)　`RMSNorm.kernel：tXsRes，tXrRes … gdn_verify_kernel_mtp：cute.slice_(r_h, (1, None))，ht_o1`

- [cute.autovec_copy（3）](call-cute-autovec-copy-3.md)　`gdn_verify_kernel_mtp：cute.slice_(r_h, (1, None))，inter_tile … gdn_wide_vec_kernel：ht0，r_hb0，l1c_evict_priority=cute.nvgp`

- [cute.autovec_copy（4）](call-cute-autovec-copy-4.md)　`gdn_wide_vec_kernel：ht0_pre，r_hb0，l1c_evict_priority=cute. … smem_store_f32x4_sw128：data，smem_t`

- [cute.ceil_div（1）](call-cute-ceil-div-1.md)　`AddRMSNormFP4QuantKernel.__call__：M，self.rows_per_block … FFPAAttnFwdSm90SplitD.__call__：cute.size(mQ.shape[0])，self.t`

- [cute.ceil_div（2）](call-cute-ceil-div-2.md)　`FFPAAttnSm80SplitDPersistQ.__call__：mQ.shape[0]，self.tile_m … MLACorrectionRole._get_k_tile_count：k_tile_total，split_kv`

- [cute.ceil_div（3）](call-cute-ceil-div-3.md)　`MLAFP8LoaderKRole._get_k_tile_count：K，self.mma_qk_tiler[1] … _create_jit_functions.run_small_batch_varlen：V，TILE_V_SMALL`

- [cute.ceil_div（4）](call-cute-ceil-div-4.md)　`cluster_reduce：num_total，32 … tile_atom_to_shape_SF_strided：shape[1]，sf_vec_size * 4`

- [cute.compile（1）](call-cute-compile-1.md)　`host_function … _get_compiled_kernel_mxfp8_linear：kernel_obj，input_fake，ou`

- [cute.compile（2）](call-cute-compile-2.md)　`_get_compiled_kernel_mxfp8_swizzled：kernel_obj，input_fake， … test_unary_ops：_unary_ops_host，*args`

- [cute.composition（1）](call-cute-composition-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_m … SoftmaxRole.step：tScS.layout，cute.make_layout((128, 2))`

- [cute.composition（2）](call-cute-composition-2.md)　`SoftmaxRole.step：tScS.layout，cute.make_layout((128, tilePlik … transpose_view：a，cute.make_ordered_layout(shape, order=order`

- [cute.copy（1）](call-cute-copy-1.md)　`AddRMSNormFP4QuantKernel.kernel：copy_atom_load_async，tRgR， … BlackwellMultiHeadLatentAttentionForwardFP16.rescale：tmem_stor`

- [cute.copy（2）](call-cute-copy-2.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.softmax：smem_tile … ChunkGlaFwdO.kernel：atom=tma_atom_a，src=bSG_gA[None, epi_til`

- [cute.copy（3）](call-cute-copy-3.md)　`ChunkGlaFwdO.kernel：atom=tma_atom_g，src=bSG_gG[None, epi_til … DenseGemmKernel.kernel：tma_atom_b，tBgB[None, k_tile_idx]，t`

- [cute.copy（4）](call-cute-copy-4.md)　`DenseGemmKernel.kernel：tma_atom_b，tBgB[None, producer_handle … FlashAttentionBackwardSm80.load_K：gmem_thr_copy，tKgK[None, n`

- [cute.copy（5）](call-cute-copy-5.md)　`FlashAttentionBackwardSm80.load_Q_LSE：gmem_tiled_copy_LSE，tL … FusedAddRMSNormQuantKernel.kernel：copy_atom_sync，tWgW，tWrW`

- [cute.copy（6）](call-cute-copy-6.md)　`FusedAddRMSNormQuantKernel.kernel：copy_atom_sync，tXgX，tXrX … GroupedQueryAttentionDecode.decode：tmem_store_atom_o，tOrO_dm`

- [cute.copy（7）](call-cute-copy-7.md)　`GroupedQueryAttentionDecode.decode.colsum_load：tmem_load_atom_ … KDAChunkwise.kernel：tiled_s2r_q，tRS_rQ，tRS_sQ[None, None,`

- [cute.copy（8）](call-cute-copy-8.md)　`KDAChunkwise.kernel：tiled_s2r_q，tRS_sQ[None, None, None, q_s … MLAComputeRole.softmax：smem_tiled_copy，rP_copy_view，sP_cop`

- [cute.copy（9）](call-cute-copy-9.md)　`MLAComputeRole.softmax：tmem_red_tiled_copy，tTR_tAcc_red，(t … MoEMicroKernel.kernel：smem_copy_A，csA_p[None, None, k_next]`

- [cute.copy（10）](call-cute-copy-10.md)　`MoEMicroKernel.kernel：smem_copy_A，csA_phase2[None, None, 0] … PersistentDenseGemmKernel.epilogue：tiled_copy_t2r，tTR_tAcc_m`

- [cute.copy（11）](call-cute-copy-11.md)　`PersistentDenseGemmKernel.epilogue_tma_store：tiled_copy_r2s， … Sm100BlockScaledPersistentDenseGemmKernel.kernel：tiled_copy_r2`

- [cute.copy（12）](call-cute-copy-12.md)　`Sm100BlockScaledPersistentDenseGemmKernel.kernel：tiled_copy_s2 … dKGemmKernel.kernel：tiled_copy_I，tIgI[None, None, m_tile, to`

- [cute.copy（13）](call-cute-copy-13.md)　`dKGemmKernel.kernel：tma_atom_Q，tBgQ_slice[None, n_tile, 0]， … tma_get_copy_fn.copy_tma：atom，src[None, src_idx]，dst[None,`

- [cute.copy（14）](call-cute-copy-14.md)　`tma_get_copy_fn.copy_tma：atom，src[None, src_idx]，dst[None, … tma_get_copy_fn.copy_tma_single_stage：atom，src，dst，None=`

- [cute.core.slice_](call-cute-core-slice.md)　`sm100_4x4x1_kernel_builder.kernel：bufferA，(None, None, None, … sm100_4x4x1_kernel_builder.kernel：bufferB，(None, None, None,`

- [cute.cosize（1）](call-cute-cosize-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.__call__.SharedStorage：self.a_ … ChunkDeltaRulePreScanFused.__call__.SharedStorage：u_epi_staged`

- [cute.cosize（2）](call-cute-cosize-2.md)　`ChunkDeltaRulePreScanFused.__call__.SharedStorage：w_smem_stage … FlashAttentionBackwardSm100.__call__.SharedStorage：self.sKt_la`

- [cute.cosize（3）](call-cute-cosize-3.md)　`FlashAttentionBackwardSm100.__call__.SharedStorage：self.sLSE_l … LinearAttentionChunkwise.__call__.SharedStorage：v_smem_layout_`

- [cute.cosize（4）](call-cute-cosize-4.md)　`LinearAttentionChunkwiseDecay.__call__.SharedStorage：k_smem_la … TileLoad.smem_struct_field：smem_layout`

- [cute.cosize（5）](call-cute-cosize-5.md)　`TileStore.smem_struct_field：smem_layout … sm120_make_smem_layout_sfb：cute.filter_zeros(smem_layout)`

- [cute.domain_offset（1）](call-cute-domain-offset-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue：(b … FFPAAttnFwdSm80SplitD.kernel：(seqlen.offset_q, 0)，mQ[None, N`

- [cute.domain_offset（2）](call-cute-domain-offset-2.md)　`FFPAAttnFwdSm90SplitD.apply_score_mod：(m_block * self.tile_m,  … LoaderRole.run：logical_offset_mK，mK_kdl`

- [cute.domain_offset（3）](call-cute-domain-offset-3.md)　`LoaderRole.run：logical_offset_mQ，mQ_qdl … offset_ragged_tensor：offset_tuple，T[index_tuple]`

- [cute.filter_zeros（1）](call-cute-filter-zeros-1.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：tBgSFB … MoEStaticKernel.kernel：tAgSFA`

- [cute.filter_zeros（2）](call-cute-filter-zeros-2.md)　`MoEStaticKernel.kernel：tAsSFA … tma_get_copy_fn：s`

- [cute.flat_divide（1）](call-cute-flat-divide-1.md)　`AlphaProcessor.run：vecs，(WARP_SIZE,) … FlashAttentionForwardSm100Simple.load：gQ，(self.mma_tiler_qk[`

- [cute.flat_divide（2）](call-cute-flat-divide-2.md)　`GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32： … MLAFP8LoaderVRole._setup_tma_partitions：v_params.mCLT，(self.`

- [cute.flat_divide（3）](call-cute-flat-divide-3.md)　`MLALoaderRole._setup_tma_partitions：qk_params.mQL，mma_qk_til … sm100_4x4x1_kernel_builder.kernel：tDgD，epi_tile`

- [cute.gemm（1）](call-cute-gemm-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：tiled_mma，accumulator … KDAChunkwise.kernel：tiled_mma_subchunk，tKKrKK_2_1，tQKrK_2_`

- [cute.gemm（2）](call-cute-gemm-2.md)　`KDAChunkwise.kernel：tiled_mma_subchunk，tKKrKK_2_2，tQKrK_2_ … sgemm_kernel：tiled_mma，tCrC，tCrA[None, None, mma_k_idx]，`

- [cute.group_modes（1）](call-cute-group-modes-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：gA_mkl，0，2 … CPDeltaRuleTPrecomputeSm90.load_k_tile_tma：sK_DS，0，2`

- [cute.group_modes（2）](call-cute-group-modes-2.md)　`ChunkDeltaRuleFwdH._epilog_partition：gC_epi，0，2 … FlashAttentionMLAForwardSm100.load：sQ，0，3`

- [cute.group_modes（3）](call-cute-group-modes-3.md)　`FlashAttentionMLAForwardSm100.load：sQv，0，3 … LoaderRole.run：tSgK_kdl，0，3`

- [cute.group_modes（4）](call-cute-group-modes-4.md)　`LoaderRole.run：tSgQ_qdl，0，3 … QKRMSNormKernel.kernel：gX_3d，0，2`

- [cute.group_modes（5）](call-cute-group-modes-5.md)　`QKRMSNormKernel.kernel：gY_3d，0，2 … cvt_sf_MKL_to_M32x4xrm_K4xrk_L：sf_mma_tensor，0，3`

- [cute.group_modes（6）](call-cute-group-modes-6.md)　`cvt_sf_MKL_to_M32x4xrm_K4xrk_L：sf_mma_tensor，1，3 … tma_get_copy_fn：smem_tensor，0，group_rank_smem`

- [cute.local_tile（1）](call-cute-local-tile-1.md)　`AddRMSNormFP4QuantKernel.kernel：原 tensor为 idX，tile为 tiler_mn … ChunkKdaBwdWyDqkgFused.kernel：原 tensor为 rDA2，tile为 (8,)，til`

- [cute.local_tile（2）](call-cute-local-tile-2.md)　`ChunkKdaBwdWyDqkgFused.kernel：原 tensor为 rDg，tile为 (4,)，tile … FFPAAttnBwdDQSm80SplitDGeneric.kernel：原 tensor为 mK[batch_idx,`

- [cute.local_tile（3）](call-cute-local-tile-3.md)　`FFPAAttnBwdDQSm80SplitDGeneric.kernel：原 tensor为 mQ[batch_idx,  … FlashAttentionBackwardPreprocess.kernel：原 tensor为 mLSElog2_cur`

- [cute.local_tile（4）](call-cute-local-tile-4.md)　`FlashAttentionBackwardPreprocess.kernel：原 tensor为 mO_cur，tile … FlashAttentionForwardSm90.load：原 tensor为 mK_cur，tile为 (self.`

- [cute.local_tile（5）](call-cute-local-tile-5.md)　`FlashAttentionForwardSm90.load：原 tensor为 mK_cur，tile为 (self. … GroupedQueryAttentionDecodePaged.decode：原 tensor为 mV，tile为 (`

- [cute.local_tile（6）](call-cute-local-tile-6.md)　`GroupedQueryAttentionDecodePaged.decode：原 tensor为 tBsP_nm，til … RMSNormKernel.kernel：原 tensor为 mX，tile为 tiler_mn，tile 坐标为`

- [cute.local_tile（7）](call-cute-local-tile-7.md)　`RMSNormKernel.kernel：原 tensor为 mY，tile为 tiler_mn，tile 坐标为  … gdn_decode_bf16state_mtp_ilp4_kernel：原 tensor为 intermediate_st`

- [cute.local_tile（8）](call-cute-local-tile-8.md)　`gdn_decode_bf16state_mtp_ilp4_kernel：原 tensor为 intermediate_st … gdn_verify_kernel_mtp：原 tensor为 h_write_view，tile为 (1, vec_s`

- [cute.local_tile（9）](call-cute-local-tile-9.md)　`gdn_verify_kernel_mtp：原 tensor为 h_write_view，tile为 (1, vec_s … gdn_wide_vec_kernel：原 tensor为 intermediate_states，tile为 (1,`

- [cute.local_tile（10）](call-cute-local-tile-10.md)　`gdn_wide_vec_kernel：原 tensor为 intermediate_states，tile为 (1,  … store_h_smem_to_gmem：原 tensor为 h_sh_chunk，tile为 (8, 64)，til`

- [cute.logical_divide（1）](call-cute-logical-divide-1.md)　`BlackwellFusedMultiHeadAttentionForward.softmax_step：原布局或 tenso … build_mla_fp8_launch_params：原布局或 tensor为 q_latent_smem_layout_`

- [cute.logical_divide（2）](call-cute-logical-divide-2.md)　`build_mla_fp8_launch_params：原布局或 tensor为 vc_smem_layout_for_tm … sum_swap_shuffle：原布局或 tensor为 X，tiler为 cute.make_layout(elem`

- [cute.make_copy_atom（1）](call-cute-make-copy-atom-1.md)　`AddRMSNormFP4QuantKernel.kernel：cute.nvgpu.CopyUniversalOp()， … CollectiveInverse.blockwise_16x16_to_32x32：warp.StMatrix8x8x16`

- [cute.make_copy_atom（2）](call-cute-make-copy-atom-2.md)　`CollectiveInverse.blockwise_32x32_to_64x64：warp.LdMatrix8x8x16 … FlashAttentionForwardCombine._setup_attributes：cpasync.CopyG2S`

- [cute.make_copy_atom（3）](call-cute-make-copy-atom-3.md)　`FlashAttentionForwardCombine._setup_attributes：cute.nvgpu.Copy … GroupedQueryAttentionDecode.decode：tmem_load_op_s，acc_dtype`

- [cute.make_copy_atom（4）](call-cute-make-copy-atom-4.md)　`GroupedQueryAttentionDecode.decode：tmem_store_op_l，acc_dtype … MLACorrectionRole.get_correction_factor：tcgen05.copy.Ld32x32bO`

- [cute.make_copy_atom（5）](call-cute-make-copy-atom-5.md)　`MLAPageTableLoaderRole.run：cpasync.CopyG2SOp(cache_mode=cpasyn … _FullyFusedDeltaRuleSm120.compute_loop_body：warp.StMatrix8x8x1`

- [cute.make_copy_atom（6）](call-cute-make-copy-atom-6.md)　`_FullyFusedDeltaRuleSm120.qk_store：warp.StMatrix8x8x16bOp(tran … tmem_store_atom_from_load_atom：store_op，dst_dtype`

- [cute.make_fragment（1）](call-cute-make-fragment-1.md)　`DenseGemmKernel._predicate_cpasync_rows：cute.make_layout((cute … score_mod_stress_multi_buffer：1，cutlass.Int32`

- [cute.make_fragment（2）](call-cute-make-fragment-2.md)　`score_mod_stress_multi_buffer：1，dtype … warp_reduce：val.shape，val.dtype`

- [cute.make_fragment_like（1）](call-cute-make-fragment-like-1.md)　`AddRMSNormFP4QuantKernel.kernel：tRgO … FlashAttentionBackwardSm80.load_Q_LSE：tQpQ[None, 0, None]`

- [cute.make_fragment_like（2）](call-cute-make-fragment-like-2.md)　`FlashAttentionBackwardSm80.load_V：tVpV[None, 0, None] … cvt_copy：src，dst.element_type，loc=loc，ip=ip`

- [cute.make_fragment_like（3）](call-cute-make-fragment-like-3.md)　`dKGemmKernel.epilogue_scatter_reduce：tCsC[None, None, 0, 0] … smem_load_bf16x8_sw128：smem_t`

- [cute.make_identity_tensor（1）](call-cute-make-identity-tensor-1.md)　`AddRMSNormFP4QuantKernel.kernel：mX.shape … FFPAAttnBwdPreprocess.kernel：blk_shape`

- [cute.make_identity_tensor（2）](call-cute-make-identity-tensor-2.md)　`FFPAAttnFwdSm80SplitD.load_K：(self.tile_n, self.tile_hdim) … FusedAddRMSNormQuantKernel.kernel：mX.shape`

- [cute.make_identity_tensor（3）](call-cute-make-identity-tensor-3.md)　`GatedDeltaNetChunkedKernel._load_initial_state：(self.mma_tiler … _FullyFusedDeltaRuleSm120.kv_load：(self.D, self.D)`

- [cute.make_identity_tensor（4）](call-cute-make-identity-tensor-4.md)　`_FullyFusedDeltaRuleSm120.kv_store：(self.D, self.D) … test_tmem_store_shapes：tmem_shape`

- [cute.make_layout（1）](call-cute-make-layout-1.md)　`AddRMSNormFP4QuantKernel.__call__：tv_shape，stride=tv_stride … BlackwellFusedMultiHeadAttentionForward.kernel：cute.slice_(clu`

- [cute.make_layout（2）](call-cute-make-layout-2.md)　`BlackwellFusedMultiHeadAttentionForward.kernel：len(self.softma … BlackwellMultiLatentAttentionForward.initialize_workspace：(wor`

- [cute.make_layout（3）](call-cute-make-layout-3.md)　`BlackwellMultiLatentAttentionForward.reduction_kernel：MAX_SPLI … ChunkDeltaRuleFwdH.__call__：(K, T, (H, data_B))，stride=(1, H`

- [cute.make_layout（4）](call-cute-make-layout-4.md)　`ChunkDeltaRuleFwdH.__call__：(K, T, (HV, data_B))，stride=(1,  … ChunkKdaBwdWyDqkgFused._epilog_partition_varlen：1`

- [cute.make_layout（5）](call-cute-make-layout-5.md)　`ChunkKdaBwdWyDqkgFused._tma_partition_A：1 … FFPAAttnBwdDQSm90SplitD.kernel：(self.tile_m, self.A_stage)，s`

- [cute.make_layout（6）](call-cute-make-layout-6.md)　`FFPAAttnBwdDQSm90SplitD.load：1 … FlashAttentionBackwardSm90.mma_one_m_block：tdQsdQaccum.shape`

- [cute.make_layout（7）](call-cute-make-layout-7.md)　`FlashAttentionForwardBase._setup_attributes：(1, async_copy_ele … FusedAddRMSNormQuantKernel.kernel：(tiler_mn[0],)，stride=(0,)`

- [cute.make_layout（8）](call-cute-make-layout-8.md)　`GatedDeltaNetChunkedKernel.__call__：(beta.shape[0], (h_r, h_qv … GroupedQueryAttentionDecode.decode：(blk_tile_n, max_reduction_`

- [cute.make_layout（9）](call-cute-make-layout-9.md)　`GroupedQueryAttentionDecode.decode：(blk_tile_n, warpgroup_warp … LinearAttentionChunkwise.epilog_gmem_copy_and_partition：1`

- [cute.make_layout（10）](call-cute-make-layout-10.md)　`LinearAttentionChunkwise.tma_partition_for_mma_operand：1 … MoEMicroKernel.kernel：(1, *cta_layout_mnk.shape)`

- [cute.make_layout（11）](call-cute-make-layout-11.md)　`MoEMicroKernel.kernel：cute.slice_(cta_layout_mnk, (0, None, 0) … Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call`

- [cute.make_layout（12）](call-cute-make-layout-12.md)　`Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compu … _FullyFusedDeltaRuleSm120.__call__：(self.BLK_KV, self.alpha_be`

- [cute.make_layout（13）](call-cute-make-layout-13.md)　`_FullyFusedDeltaRuleSm120.__call__：(self.BLK_Q, AlphaProcessor … build_fmha_launch_params：cluster_shape_mnk`

- [cute.make_layout（14）](call-cute-make-layout-14.md)　`build_mla_fp8_launch_params：config.cluster_shape_mnk … gdn_wide_vec_kernel_t1：(T, 3)，stride=(3, 1)`

- [cute.make_layout（15）](call-cute-make-layout-15.md)　`gdn_wide_vec_kernel_t1：(T, K)，stride=(K + 8, 1) … run_gdn_decode_kernel_small_batch_pretranspose：(1, 4)`

- [cute.make_layout（16）](call-cute-make-layout-16.md)　`run_gdn_decode_kernel_small_batch_pretranspose：(4, 32)，strid … unpack_gqa_layout：shape_unpacked，stride=stride_unpacked`

- [cute.make_ordered_layout（1）](call-cute-make-ordered-layout-1.md)　`AddRMSNormFP4QuantKernel.kernel：tiler_mn，order=(1, 0) … GemmSymmetricMixin.epilogue：epi_tile_shape，order=(0, 1) if c`

- [cute.make_ordered_layout（2）](call-cute-make-ordered-layout-2.md)　`GroupedQueryAttentionDecode.decode：tCtS_shape，order=((2, 0), … transpose_view：shape，order=order`

- [cute.make_ptr（1）](call-cute-make-ptr-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd：sQ … smem_store_f32x4_sw128：Float32，(raw_ptr + elem_offset).toint`

- [cute.make_ptr（2）](call-cute-make-ptr-2.md)　`swizzle_ptr：ptr.dtype，ptr_int，ptr.memspace，assumed_align`

- [cute.make_rmem_tensor（1）](call-cute-make-rmem-tensor-1.md)　`AlphaProcessor.run：num_iters，cutlass.Float32 … ChunkDeltaRuleFwdH.kernel：tTR_rWH.shape，self.io_dtype`

- [cute.make_rmem_tensor（2）](call-cute-make-rmem-tensor-2.md)　`ChunkDeltaRuleFwdH.kernel：tTR_sKV.shape，self.acc_dtype … FFPAAttnBwdPreprocess.kernel：cute.size(tOrO, mode=[1])，Float`

- [cute.make_rmem_tensor（3）](call-cute-make-rmem-tensor-3.md)　`FFPAAttnFwdSm80SplitD.kernel：acc_shape_O，Float32 … GemmGatedMixin.epi_visit_subtile：tRS_rAuxOut_layout.shape，se`

- [cute.make_rmem_tensor（4）](call-cute-make-rmem-tensor-4.md)　`GemmNormActMixin.epi_visit_subtile：tRS_rD.layout.shape，self. … MatrixInverse64x64.make_acc_as_a：a_layout，dtype=dtype`

- [cute.make_rmem_tensor（5）](call-cute-make-rmem-tensor-5.md)　`MoEDynamicKernel.kernel：(16,)，cutlass.Float32 … VecReduce.begin：vec_mma_layout，Float32`

- [cute.make_rmem_tensor（6）](call-cute-make-rmem-tensor-6.md)　`W4A16GemmKernel._run_mma_pipeline：(2, 2)，Uint32 … gdn_verify_kernel_mtp_inline：cute.make_layout((T,), stride=(1,`

- [cute.make_rmem_tensor（7）](call-cute-make-rmem-tensor-7.md)　`gdn_verify_kernel_mtp_inline：cute.make_layout((vec_size,), str … score_mod_global_logical_rel_plus_kv_bias：1，dtype`

- [cute.make_rmem_tensor（8）](call-cute-make-rmem-tensor-8.md)　`score_mod_global_q_and_kv_bias：1，cutlass.Int32 … warp_reduce：val.shape，val.dtype`

- [cute.make_rmem_tensor_like（1）](call-cute-make-rmem-tensor-like-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clea … KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32：tOrO_cv，`

- [cute.make_rmem_tensor_like（2）](call-cute-make-rmem-tensor-like-2.md)　`KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64：tOrO，ma … sr_cvt_copy：src，dst.element_type`

- [cute.make_tensor（1）](call-cute-make-tensor-1.md)　`AddRMSNormFP4QuantKernel.kernel：mW.iterator，mW_expanded_layo … BlackwellFusedMultiHeadAttentionForward.kernel：cute.recast_ptr`

- [cute.make_tensor（2）](call-cute-make-tensor-2.md)　`BlackwellFusedMultiHeadAttentionForward.kernel：cute.recast_ptr … BlackwellMultiLatentAttentionForward.initialize_workspace：acc_`

- [cute.make_tensor（3）](call-cute-make-tensor-3.md)　`BlackwellMultiLatentAttentionForward.reduction_kernel：lse_scal … ChunkDeltaRuleFwdH.kernel：tmem_ptr + self.tmem_wh_off，tCtAcc`

- [cute.make_tensor（4）](call-cute-make-tensor-4.md)　`ChunkDeltaRuleFwdH.kernel：vnew_chunk_ptr，cute.make_layout((s … CorrectionRole.run：tScS.iterator，tScS_vec_layout`

- [cute.make_tensor（5）](call-cute-make-tensor-5.md)　`CorrectionRole.run：tStS.iterator + self.tmem_vec0_offset，tSt … FlashAttentionBackwardSm90.epilogue_dKV：sVaccum_ptr，sdKaccum`

- [cute.make_tensor（6）](call-cute-make-tensor-6.md)　`FlashAttentionBackwardSm90.epilogue_dKV：sVaccum_ptr，sdVaccum … FlashAttentionSparseMLABackwardSm100.__call__：mIndexTopk.itera`

- [cute.make_tensor（7）](call-cute-make-tensor-7.md)　`FlashAttentionSparseMLABackwardSm100.__call__：mScaleP.iterator … GroupedQueryAttentionDecode.decode：cute.recast_ptr(tmem_ptr +`

- [cute.make_tensor（8）](call-cute-make-tensor-8.md)　`GroupedQueryAttentionDecode.decode：sO_iterator，smem_layout_o … KDAChunkwise.kernel：tTR_rKV.iterator，layout=tmem_store_rAccK`

- [cute.make_tensor（9）](call-cute-make-tensor-9.md)　`KDAChunkwise.make_acc_as_a：a_tensor.iterator，layout=acc.layo … MaskedBatchedMatmulCuteDSL.__call__：sfb_ptr，layout=cute.make`

- [cute.make_tensor（10）](call-cute-make-tensor-10.md)　`MaskedBatchedMatmulCuteDSL.__call__：topk_weights_ptr，layout= … SSDKernel.epilog_make_d：smem_d.iterator，cute.make_layout((*s`

- [cute.make_tensor（11）](call-cute-make-tensor-11.md)　`SSDKernel.epilog_make_delta：smem_cumsum_delta.iterator，cute. … SoftmaxRole.run：tStS.iterator + tmem_p_offset，tStS_P_layout`

- [cute.make_tensor（12）](call-cute-make-tensor-12.md)　`SoftmaxRole.run：tStS.iterator + tmem_vec_offset，tStS_vec_lay … copy_partition_S_vec：sVec.iterator，cute.make_layout(shape, s`

- [cute.make_tensor（13）](call-cute-make-tensor-13.md)　`copy_torch_fp4_tensor_kernel：a_ptr，layout=cute.make_ordered_ … unpack_gqa_layout：T.iterator，cute.make_layout(shape_unpacked`

- [cute.make_tiled_copy](call-cute-make-tiled-copy.md)　`AddRMSNormFP4QuantKernel.kernel：copy atom为 copy_atom_load_asyn … make_tmem_copy：copy atom为 tmem_copy_atom，目标分片/映射为 layout_tv`

- [cute.make_tiled_copy_A](call-cute-make-tiled-copy-a.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：copy atom为 atom_copy_ld … make_tiled_copy_B：copy atom为 copy_atom，目标分片/映射为 tiled_mma`

- [cute.make_tiled_copy_B](call-cute-make-tiled-copy-b.md)　`CollectiveInverse.blockwise_16x16_to_32x32：copy atom为 b_atom， … make_tiled_copy_B：copy atom为 copy_atom，目标分片/映射为 tiled_mma`

- [cute.make_tiled_copy_C](call-cute-make-tiled-copy-c.md)　`CPDeltaRuleFixupSm90.run_fixup_loop：copy atom为 copy_atom，目标分片 … load_tensor_as_c：copy atom为 ldsm_atom，目标分片/映射为 tiled_mma`

- [cute.make_tiled_copy_C_atom](call-cute-make-tiled-copy-c-atom.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：copy atom为 copy_atom_C … epilog_smem_copy_atom：copy atom为 copy_atom_C，目标分片/映射为 tiled_`

- [cute.make_tiled_copy_D](call-cute-make-tiled-copy-d.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.softmax：copy atom为 … sm100_4x4x1_kernel_builder.kernel：copy atom为 cute.make_copy_at`

- [cute.make_tiled_copy_S](call-cute-make-tiled-copy-s.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：copy atom为 copy_atom_r2 … get_smem_store_epi：copy atom为 copy_atom，目标分片/映射为 tiled_copy_`

- [cute.make_tiled_copy_tv（1）](call-cute-make-tiled-copy-tv-1.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：copy atom为  … run_gdn_decode_kernel_small_batch_pretranspose：copy atom为 copy`

- [cute.make_tiled_copy_tv（2）](call-cute-make-tiled-copy-tv-2.md)　`run_la_decode_kernel_big_batch_pretranspose：copy atom为 copy_at … tiled_copy_2d：copy atom为 copy_atom，目标分片/映射为 thr_layout，值或线程`

- [cute.make_tiled_mma](call-cute-make-tiled-mma.md)　`BlackwellDenseGemmBf16Fp4Kernel._setup_attributes：atom为 op，线程 … sgemm_host：atom为 mma_op，线程布局为 atom_layout_mnk=mma_atoms_layo`

- [cute.nvgpu.cpasync.create_tma_multicast_mask](call-cute-nvgpu-cpasync-create-tma-multicast-mask.md)　`PipelineCpAsyncUmma._compute_peer_cta_mask：cta_layout_vmnk，b … PipelineTmaUmma._compute_mcast_arrival_mask：cta_layout_vmnk，`

- [cute.nvgpu.cpasync.make_tiled_tma_atom](call-cute-nvgpu-cpasync-make-tiled-tma-atom.md)　`BlackwellDenseGemmBf16Fp4Kernel._make_tma_atoms_and_tensors：op … build_fmha_launch_params：tma_store_op，o，o_smem_layout，ep`

- [cute.nvgpu.cpasync.prefetch_descriptor](call-cute-nvgpu-cpasync-prefetch-descriptor.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：tma_atom_a … LinearAttentionChunkwiseDecay.kernel：tma_atom_v`

- [cute.nvgpu.cpasync.tma_partition](call-cute-nvgpu-cpasync-tma-partition.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：TMA 或 CTA 坐标为 tma_atom_ … kernel：TMA 或 CTA 坐标为 tma_atom_b，CTA 布局或分片为 block_in_cluster_`

- [cute.nvgpu.tcgen05.make_tmem_copy](call-cute-nvgpu-tcgen05-make-tmem-copy.md)　`sm100_4x4x1_kernel_builder.kernel：copy_atom_t2r，acc_epi_div`

- [cute.rank（1）](call-cute-rank-1.md)　`BlackwellFusedMultiHeadAttentionBackward.__call__：K.layout … VecLoad.begin_loop：tDsV`

- [cute.rank（2）](call-cute-rank-2.md)　`_as_bshkrd_tensor：tensor.layout … transpose_view：a`

- [cute.recast_ptr（1）](call-cute-recast-ptr-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：sB_packed.iterator，dt … FlashAttentionBackwardSm100.compute_loop：sdS_xchg.iterator，s`

- [cute.recast_ptr（2）](call-cute-recast-ptr-2.md)　`FlashAttentionBackwardSm100.kernel：sK.iterator，sKt_layout.in … TensorSpec.with_tmem：ptr，dtype=self.dtype`

- [cute.recast_ptr（3）](call-cute-recast-ptr-3.md)　`TmemOperandA.view：base_ptr + col_offset，dtype=A.dtype … dQdQvGemmKernel.kernel：sV.iterator，sdQv_layout.inner，self.`

- [cute.runtime.make_fake_compact_tensor（1）](call-cute-runtime-make-fake-compact-tensor-1.md)　`_compile_block_scaled_gemm：ab_cutlass_dtype，(sym_m, sym_k)， … _get_compiled_qk_rmsnorm_kernel：dtype，(head_dim,)，assumed_`

- [cute.runtime.make_fake_compact_tensor（2）](call-cute-runtime-make-fake-compact-tensor-2.md)　`_get_compiled_rmsnorm_kernel：dtype，(H,)，assumed_align=16 … compile_w4a16_fused_moe：cutlass.Float32，(max(fc1_cols * max_`

- [cute.runtime.make_fake_compact_tensor（3）](call-cute-runtime-make-fake-compact-tensor-3.md)　`compile_w4a16_fused_moe：cutlass.Float32，(max(hidden_size * m … compile_w4a16_topk_sum：cutlass_dtype，(m * topk * hidden_size`

- [cute.select（1）](call-cute-select-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__：K_ … BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tm`

- [cute.select（2）](call-cute-select-2.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma：self.mma_pv_t … ChunkKdaBwdWyDqkgFused.kernel：vloop_opB_smem，mode=[0, 1, 2]`

- [cute.select（3）](call-cute-select-3.md)　`EpilogueRole.partition_output：self.pv_mma_tiler，mode=[0, 1] … FlashAttentionForwardSm100.__call__：mO.layout，mode=O_layout_`

- [cute.select（4）](call-cute-select-4.md)　`FlashAttentionForwardSm100.__call__：mQ.layout，mode=Q_layout_ … GemmSm100.kernel：self.mma_tiler，[1, 2]`

- [cute.select（5）](call-cute-select-5.md)　`GemmSm100.kernel：self.mma_tiler_sfb，[1, 2] … PagedKVManager._flatten_smem_sm100：sX_pi.layout，mode=[1, 0]`

- [cute.select（6）](call-cute-select-6.md)　`PagedKVManager.load_KV：sX_pi.layout，mode=[1, 0] … select：a.layout，mode`

- [cute.size（1）](call-cute-size-1.md)　`AlphaProcessor.run：vecs.shape[0] … BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue_wri`

- [cute.size（2）](call-cute-size-2.md)　`BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel：qk_til … CPDeltaRuleMNPrecomputeSm90.__call__：t_tma_layout`

- [cute.size（3）](call-cute-size-3.md)　`CPDeltaRuleMNPrecomputeSm90.__call__：v_tma_layout_ds … DenseGemmKernel._get_layoutSFB_TV：perm_n_layout`

- [cute.size（4）](call-cute-size-4.md)　`DenseGemmKernel._get_layoutSFB_TV：thr_layout_vmnk[1] … FFPAAttnBwdDQSm90SplitD.__call__：mQ.shape[0]`

- [cute.size（5）](call-cute-size-5.md)　`FFPAAttnBwdDQSm90SplitD.__call__：mQ.shape[2] … FlashAttentionBackwardSm100.dQacc_reduce：tdQrdQ_t2r_shape，mo`

- [cute.size（6）](call-cute-size-6.md)　`FlashAttentionBackwardSm100.epilogue_dKV：tdKrdK_t2r，mode=[1] … FlashAttentionForwardSm100.correction_rescale：tOrO_frg`

- [cute.size（7）](call-cute-size-7.md)　`FlashAttentionForwardSm100.kernel：tiled_mma_qk.thr_id.shape … GemmDGatedMixin.epi_visit_subtile：tDrColVec_mn，mode=[0]`

- [cute.size（8）](call-cute-size-8.md)　`GemmDGatedMixin.epi_visit_subtile：tDrColVec_mn，mode=[1] … KDAChunkwise.kernel：tQKcMqk_subchunk`

- [cute.size（9）](call-cute-size-9.md)　`KDAChunkwise.kernel：tQcMq_half … MoEStaticKernel.kernel：tRS_rGate，mode=[1]`

- [cute.size（10）](call-cute-size-10.md)　`MoEStaticKernel.kernel：tRS_rGate，mode=[2] … SSDKernel._compute_grid：y，mode=[3]`

- [cute.size（11）](call-cute-size-11.md)　`SSDKernel._compute_grid：y，mode=[4] … Sm103BlockScaledPersistentDenseGemmKernel.kernel：gA_mkl，mode`

- [cute.size（12）](call-cute-size-12.md)　`Sm103BlockScaledPersistentDenseGemmKernel.kernel：tiled_mma.thr … _FullyFusedDeltaRuleSm120.__call__：q_smem_layout`

- [cute.size（13）](call-cute-size-13.md)　`_FullyFusedDeltaRuleSm120.__call__：v_smem_layout … compute_sm100_fmha_grid：o_shape[2][0]`

- [cute.size（14）](call-cute-size-14.md)　`compute_sm100_fmha_grid：o_shape[2][1] … gemm：tCsA.shape[2]`

- [cute.size（15）](call-cute-size-15.md)　`gemm_ptx：tCrA.shape[2] … score_mod_alibi_vectorized：abs_diff.shape`

- [cute.size（16）](call-cute-size-16.md)　`score_mod_causal_vectorized：mask.shape … warp_reduce：val.shape`

- [cute.size_in_bytes（1）](call-cute-size-in-bytes-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：cutlass.Int32，b_packe … FFPAAttnBwdDKDVSm90SplitDD384.__call__：mX.element_type，cute.`

- [cute.size_in_bytes（2）](call-cute-size-in-bytes-2.md)　`FFPAAttnBwdDQSm90SplitD.__call__：mK.element_type，sB_layout_s … MoEMicroKernel._shared_storage_size_bytes：self.a_dtype，a_sme`

- [cute.size_in_bytes（3）](call-cute-size-in-bytes-3.md)　`MoEMicroKernel._shared_storage_size_bytes：self.b_dtype，b_sme … build_mla_fp8_launch_params：q_dtype，q_rope_smem_layout`

- [cute.size_in_bytes（4）](call-cute-size-in-bytes-4.md)　`build_mla_fp8_launch_params：q_dtype，q_smem_layout … sgemm_host：cutlass.Float32，lo`

- [cute.slice_（1）](call-cute-slice-1.md)　`BlackwellDenseGemmBf16Fp4Kernel._compute_grid：tile_shape_mnk， … DenseGemmKernel.kernel：cluster_layout_vmnk，(0, None, 0, 0)`

- [cute.slice_（2）](call-cute-slice-2.md)　`DenseGemmKernel.kernel：cta_layout_mnk，(0, None, 0) … MoEDynamicKernel.kernel：sfb_smem_staged，(None, None, 0)`

- [cute.slice_（3）](call-cute-slice-3.md)　`MoEMicroKernel.kernel：a_smem_staged，(None, None, 0) … Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [cute.slice_（4）](call-cute-slice-4.md)　`Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel … gdn_verify_kernel_mtp：r_h，(1, None)`

- [cute.slice_（5）](call-cute-slice-5.md)　`gdn_verify_kernel_mtp：r_h，(2, None) … kernel：mma_tiler_mnk，(None, None, 0)`

- [cute.struct(wrapper).size_in_bytes](call-cute-struct-wrapper-size-in-bytes.md)　`调用未传显式数据参数`

- [cute.sym_int](call-cute-sym-int.md)　`调用未传显式数据参数 … _make_mla_fake_tensors：divisibility=16`

- [cute.tile_to_shape（1）](call-cute-tile-to-shape-1.md)　`CPDeltaRuleFixupSm90.__call__：原布局为 smem_layout_atom，目标形状为 (s … GroupedQueryAttentionDecodePaged.__call__：原布局为 smem_layout_ato`

- [cute.tile_to_shape（2）](call-cute-tile-to-shape-2.md)　`MoEMicroKernel._make_a_smem_layout：原布局为 a_smem_layout_atom，目标 … make_smem_layout_tma_gather_a：原布局为 a_smem_layout_atom，目标形状为`

- [cute.tiled_divide（1）](call-cute-tiled-divide-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__：cu … Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes：cu`

- [cute.tiled_divide（2）](call-cute-tiled-divide-2.md)　`Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes：cu … sm100_4x4x1_kernel_builder.kernel：cute.make_layout(CLUSTER_SHA`

- [cute.zipped_divide](call-cute-zipped-divide.md)　`BlackwellDenseGemmBf16Fp4Kernel._compute_grid：原布局或 tensor为 c， … sm100_4x4x1_kernel_builder.kernel：原布局或 tensor为 mD，tiler为 (bM`

- [cutlass.pipeline.CooperativeGroup](call-cutlass-pipeline-cooperativegroup.md)　`FFPAAttnBwdDKDVSm90SplitD.kernel：cutlass.pipeline.Agent.Thread … make_sm100_thread_cooperative_group：cutlass.pipeline.Agent.Thr`

- [cutlass.pipeline.make_pipeline_state](call-cutlass-pipeline-make-pipeline-state.md)　`FFPAAttnBwdDKDVSm90SplitD.load：cutlass.pipeline.PipelineUserTy … FlashAttentionBackwardSm90.mma：cutlass.pipeline.PipelineUserTy`

- [d_pipeline.consumer_release](call-d-pipeline-consumer-release.md)　`SSDKernel._warp_epilog：d_consumer_state`

- [d_pipeline.consumer_wait](call-d-pipeline-consumer-wait.md)　`SSDKernel._warp_epilog：d_consumer_state`

- [d_pipeline.producer_acquire](call-d-pipeline-producer-acquire.md)　`SSDKernel._warp_tma_x_deltas：d_producer_state`

- [deltas_pipeline.consumer_release](call-deltas-pipeline-consumer-release.md)　`SSDKernel._warp_epilog：deltas_consumer_state … SSDKernel._warp_pre_intra：deltas_consumer_state`

- [deltas_pipeline.consumer_wait](call-deltas-pipeline-consumer-wait.md)　`SSDKernel._warp_epilog：deltas_consumer_state，peek_deltas_ful … SSDKernel._warp_pre_intra：deltas_consumer_state，peek_deltas_`

- [deltas_pipeline.producer_acquire](call-deltas-pipeline-producer-acquire.md)　`SSDKernel._warp_tma_x_deltas：deltas_producer_state，peek_delt`

- [epi_pipeline.consumer_release](call-epi-pipeline-consumer-release.md)　`GemmBase.epilogue：epi_read_state … GemmSymmetricMixin.epilogue：epi_read_state`

- [epi_pipeline.consumer_wait](call-epi-pipeline-consumer-wait.md)　`GemmBase.epilogue：epi_read_state … GemmSymmetricMixin.epilogue：epi_read_state`

- [epi_pipeline.producer_acquire](call-epi-pipeline-producer-acquire.md)　`GemmBase.epilogue：epi_producer_state … GemmSymmetricMixin.epilogue：epi_producer_state`

- [epi_pipeline.producer_commit](call-epi-pipeline-producer-commit.md)　`GemmBase.epilogue：epi_producer_state … GemmSymmetricMixin.epilogue：epi_producer_state`

- [epi_store_pipeline.producer_acquire](call-epi-store-pipeline-producer-acquire.md)　`调用未传显式数据参数`

- [epi_store_pipeline.producer_commit](call-epi-store-pipeline-producer-commit.md)　`调用未传显式数据参数`

- [init_states_pipeline.consumer_release](call-init-states-pipeline-consumer-release.md)　`SSDKernel._warp_pre_inter：istate_consumer_state`

- [init_states_pipeline.consumer_wait](call-init-states-pipeline-consumer-wait.md)　`SSDKernel._warp_pre_inter：istate_consumer_state`

- [init_states_pipeline.producer_acquire](call-init-states-pipeline-producer-acquire.md)　`SSDKernel._warp_tma_x_deltas：istate_producer_state`

- [inter1_acc_pipeline.consumer_release](call-inter1-acc-pipeline-consumer-release.md)　`SSDKernel._warp_pre_inter：inter1_acc_consumer_state`

- [inter1_acc_pipeline.consumer_wait](call-inter1-acc-pipeline-consumer-wait.md)　`SSDKernel._warp_pre_inter：inter1_acc_consumer_state`

- [inter1_acc_pipeline.producer_acquire](call-inter1-acc-pipeline-producer-acquire.md)　`SSDKernel._warp_mma_inter：inter1_acc_producer_state，peek_int`

- [inter1_acc_pipeline.producer_commit](call-inter1-acc-pipeline-producer-commit.md)　`SSDKernel._warp_mma_inter：inter1_acc_producer_state`

- [inter1_b_pipeline.consumer_release](call-inter1-b-pipeline-consumer-release.md)　`SSDKernel._warp_mma_inter：inter1_b_consumer_state`

- [inter1_b_pipeline.consumer_wait](call-inter1-b-pipeline-consumer-wait.md)　`SSDKernel._warp_mma_inter：inter1_b_consumer_state，peek_inter`

- [inter1_b_pipeline.producer_acquire](call-inter1-b-pipeline-producer-acquire.md)　`SSDKernel._warp_pre_inter：inter1_b_producer_state，peek_wr_in`

- [inter1_b_pipeline.producer_commit](call-inter1-b-pipeline-producer-commit.md)　`SSDKernel._warp_pre_inter：inter1_b_producer_state`

- [inter2_acc_pipeline.consumer_release](call-inter2-acc-pipeline-consumer-release.md)　`SSDKernel._warp_epilog：inter2_acc_consumer_state`

- [inter2_acc_pipeline.consumer_wait](call-inter2-acc-pipeline-consumer-wait.md)　`SSDKernel._warp_epilog：inter2_acc_consumer_state，peek_rd_int`

- [inter2_acc_pipeline.producer_acquire](call-inter2-acc-pipeline-producer-acquire.md)　`SSDKernel._warp_mma_inter：inter2_acc_producer_state`

- [inter2_acc_pipeline.producer_commit](call-inter2-acc-pipeline-producer-commit.md)　`SSDKernel._warp_mma_inter：inter2_acc_producer_state`

- [inter2_p_pipeline.consumer_release](call-inter2-p-pipeline-consumer-release.md)　`SSDKernel._warp_mma_inter：inter2_p_consumer_state`

- [inter2_p_pipeline.consumer_wait](call-inter2-p-pipeline-consumer-wait.md)　`SSDKernel._warp_mma_inter：inter2_p_consumer_state`

- [inter2_p_pipeline.producer_acquire](call-inter2-p-pipeline-producer-acquire.md)　`SSDKernel._warp_pre_inter：inter2_p_producer_state`

- [inter2_p_pipeline.producer_commit](call-inter2-p-pipeline-producer-commit.md)　`SSDKernel._warp_pre_inter：inter2_p_producer_state`

- [intra1_acc_pipeline.consumer_release](call-intra1-acc-pipeline-consumer-release.md)　`SSDKernel._warp_pre_intra：intra1_acc_consumer_state`

- [intra1_acc_pipeline.consumer_wait](call-intra1-acc-pipeline-consumer-wait.md)　`SSDKernel._warp_pre_intra：intra1_acc_consumer_state，peek_rd_`

- [intra1_acc_pipeline.producer_acquire](call-intra1-acc-pipeline-producer-acquire.md)　`SSDKernel._warp_mma_intra：intra1_acc_producer_state，peek_wr_`

- [intra1_acc_pipeline.producer_commit](call-intra1-acc-pipeline-producer-commit.md)　`SSDKernel._warp_mma_intra：intra1_acc_producer_state`

- [intra2_acc_pipeline.consumer_release](call-intra2-acc-pipeline-consumer-release.md)　`SSDKernel._warp_epilog：intra2_acc_consumer_state`

- [intra2_acc_pipeline.consumer_wait](call-intra2-acc-pipeline-consumer-wait.md)　`SSDKernel._warp_epilog：intra2_acc_consumer_state，peek_rd_int`

- [intra2_acc_pipeline.producer_acquire](call-intra2-acc-pipeline-producer-acquire.md)　`SSDKernel._warp_mma_intra：intra2_acc_producer_state`

- [intra2_acc_pipeline.producer_commit](call-intra2-acc-pipeline-producer-commit.md)　`SSDKernel._warp_mma_intra：intra2_acc_producer_state`

- [intra2_q_pipeline.consumer_release](call-intra2-q-pipeline-consumer-release.md)　`SSDKernel._warp_mma_intra：intra2_q_consumer_state`

- [intra2_q_pipeline.consumer_wait](call-intra2-q-pipeline-consumer-wait.md)　`SSDKernel._warp_mma_intra：intra2_q_consumer_state`

- [intra2_q_pipeline.producer_acquire](call-intra2-q-pipeline-producer-acquire.md)　`SSDKernel._warp_pre_intra：intra2_q_producer_state`

- [intra2_q_pipeline.producer_commit](call-intra2-q-pipeline-producer-commit.md)　`SSDKernel._warp_pre_intra：intra2_q_producer_state`

- [k_pipeline.consumer_release](call-k-pipeline-consumer-release.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：k_consumer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：k_consumer_state`

- [k_pipeline.consumer_wait](call-k-pipeline-consumer-wait.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：k_consumer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：k_consumer_state`

- [k_pipeline.producer_acquire](call-k-pipeline-producer-acquire.md)　`CPDeltaRuleTPrecomputeSm90.load_k_tile_tma：k_producer_state … _FullyFusedDeltaRuleSm90.load_qkv_tma：k_producer_state`

- [k_pipeline.producer_commit](call-k-pipeline-producer-commit.md)　`CPDeltaRuleTPrecomputeSm90.load_k_tile_tma：k_producer_state … _FullyFusedDeltaRuleSm90.load_qkv_tma：k_producer_state`

- [kk_pipeline.consumer_release](call-kk-pipeline-consumer-release.md)　`_FullyFusedDeltaRuleSm90.compute_loop_body：kk_consumer_state`

- [kk_pipeline.consumer_wait](call-kk-pipeline-consumer-wait.md)　`_FullyFusedDeltaRuleSm90.compute_loop_body：kk_consumer_state`

- [kk_pipeline.producer_acquire](call-kk-pipeline-producer-acquire.md)　`CPDeltaRulePrefillSm90.run_aux_loop_body：kk_producer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：kk_producer_state`

- [kk_pipeline.producer_commit](call-kk-pipeline-producer-commit.md)　`CPDeltaRulePrefillSm90.run_aux_loop_body：kk_producer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：kk_producer_state`

- [load_k_pipeline.consumer_release](call-load-k-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk：load_k_cons`

- [load_k_pipeline.consumer_wait](call-load-k-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk：load_k_cons`

- [load_kv_pipeline.consumer_release](call-load-kv-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv：load_kv_co … BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk：load_kv_co`

- [load_kv_pipeline.consumer_wait](call-load-kv-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv：load_kv_co … BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk：load_kv_co`

- [load_kv_pipeline.producer_acquire](call-load-kv-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_t … BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_ti`

- [load_pipeline.consumer_release](call-load-pipeline-consumer-release.md)　`FlashAttentionMLAForwardSm100.mma_inner：consumer_state … NVFP4QuantizeTMAKernel.kernel：consumer_state`

- [load_pipeline.consumer_wait](call-load-pipeline-consumer-wait.md)　`FlashAttentionMLAForwardSm100.mma_inner：consumer_state … NVFP4QuantizeTMAKernel.kernel：consumer_state`

- [load_pipeline.producer_acquire](call-load-pipeline-producer-acquire.md)　`FlashAttentionMLAForwardSm100.load_inner：producer_state … NVFP4QuantizeTMAKernel.kernel：producer_state`

- [load_pt_pipeline.producer_acquire](call-load-pt-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table：l`

- [load_pt_pipeline.producer_commit](call-load-pt-pipeline-producer-commit.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table：l`

- [load_q_pipeline.consumer_release](call-load-q-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma：load_q_releas … BlackwellMultiHeadLatentAttentionForwardFP8.mma：load_q_release`

- [load_q_pipeline.consumer_wait](call-load-q-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk：load_q_con … BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk：load_q_cons`

- [load_q_pipeline.producer_acquire](call-load-q-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_ti`

- [load_v_pipeline.consumer_release](call-load-v-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv：load_v_cons`

- [load_v_pipeline.consumer_wait](call-load-v-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv：load_v_cons`

- [m_pipeline.consumer_release](call-m-pipeline-consumer-release.md)　`CPDeltaRuleFixupSm90.run_fixup_loop：m_consumer_state`

- [m_pipeline.consumer_wait](call-m-pipeline-consumer-wait.md)　`CPDeltaRuleFixupSm90.run_fixup_loop：m_consumer_state`

- [mainloop_pipe.producer_commit](call-mainloop-pipe-producer-commit.md)　`调用未传显式数据参数`

- [mainloop_pipeline.consumer_release](call-mainloop-pipeline-consumer-release.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：mainloop_consumer_state … DenseGemmKernel.kernel：mainloop_consumer_state`

- [mainloop_pipeline.consumer_wait](call-mainloop-pipeline-consumer-wait.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：mainloop_consumer_state … DenseGemmKernel.kernel：mainloop_consumer_state，peek_ab_full_`

- [mainloop_pipeline.producer_acquire](call-mainloop-pipeline-producer-acquire.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：mainloop_producer_state … DenseGemmKernel.kernel：mainloop_producer_state`

- [mainloop_pipeline.producer_commit](call-mainloop-pipeline-producer-commit.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：mainloop_producer_state … DenseGemmKernel.kernel：mainloop_producer_state`

- [meta_pipeline.consumer_release](call-meta-pipeline-consumer-release.md)　`Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [meta_pipeline.consumer_wait](call-meta-pipeline-consumer-wait.md)　`Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [meta_pipeline.producer_acquire](call-meta-pipeline-producer-acquire.md)　`Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [meta_pipeline.producer_commit](call-meta-pipeline-producer-commit.md)　`Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [ml_pipeline.consumer_release](call-ml-pipeline-consumer-release.md)　`MoEDynamicKernel.kernel：cons_state … MoEStaticKernel.kernel：cons_state`

- [ml_pipeline.consumer_wait](call-ml-pipeline-consumer-wait.md)　`MoEDynamicKernel.kernel：cons_state，peek … MoEStaticKernel.kernel：cons_state，peek`

- [ml_pipeline.producer_acquire](call-ml-pipeline-producer-acquire.md)　`MoEDynamicKernel.kernel：prod_state … MoEStaticKernel.kernel：prod_state`

- [ml_pipeline.producer_commit](call-ml-pipeline-producer-commit.md)　`MoEDynamicKernel.kernel：prod_state … MoEStaticKernel.kernel：prod_state`

- [mma_o_pipeline.producer_acquire](call-mma-o-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv：mma_o_produ`

- [mma_o_pipeline.producer_commit](call-mma-o-pipeline-producer-commit.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv：mma_o_produ`

- [n_pipeline.consumer_release](call-n-pipeline-consumer-release.md)　`CPDeltaRuleFixupSm90.run_fixup_loop：n_consumer_state`

- [n_pipeline.consumer_wait](call-n-pipeline-consumer-wait.md)　`CPDeltaRuleFixupSm90.run_fixup_loop：n_consumer_state`

- [o_pipeline.consumer_release](call-o-pipeline-consumer-release.md)　`CollectiveStoreTma.step：o_consumer_state`

- [o_pipeline.consumer_wait](call-o-pipeline-consumer-wait.md)　`CollectiveStoreTma.step：o_consumer_state`

- [o_pipeline.producer_acquire](call-o-pipeline-producer-acquire.md)　`_FullyFusedDeltaRuleSm120.compute_loop_body：o_producer_state … _FullyFusedDeltaRuleSm90.compute_loop_body：o_producer_state`

- [o_pipeline.producer_commit](call-o-pipeline-producer-commit.md)　`_FullyFusedDeltaRuleSm120.compute_loop_body：o_producer_state … _FullyFusedDeltaRuleSm90.compute_loop_body：o_producer_state`

- [phase2_pipeline.consumer_release](call-phase2-pipeline-consumer-release.md)　`MoEDynamicKernel.kernel：phase2_cons_state … MoEStaticKernel.kernel：phase2_cons_state`

- [phase2_pipeline.consumer_wait](call-phase2-pipeline-consumer-wait.md)　`MoEDynamicKernel.kernel：phase2_cons_state，phase2_peek … MoEStaticKernel.kernel：phase2_cons_state，phase2_peek`

- [phase2_pipeline.producer_acquire](call-phase2-pipeline-producer-acquire.md)　`MoEDynamicKernel.kernel：phase2_prod_state … MoEStaticKernel.kernel：phase2_prod_state`

- [phase2_pipeline.producer_commit](call-phase2-pipeline-producer-commit.md)　`MoEDynamicKernel.kernel：phase2_prod_state … MoEStaticKernel.kernel：phase2_prod_state`

- [pipe.consumer_release](call-pipe-consumer-release.md)　`kernel：cs`

- [pipe.consumer_wait](call-pipe-consumer-wait.md)　`kernel：cs`

- [pipe.producer_acquire](call-pipe-producer-acquire.md)　`kernel：ps`

- [pipeline_A.consumer_release](call-pipeline-a-consumer-release.md)　`FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block：consumer_state_ … FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block：consumer_st`

- [pipeline_A.consumer_wait](call-pipeline-a-consumer-wait.md)　`FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block：consumer_state_ … FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block：consumer_st`

- [pipeline_A.producer_acquire](call-pipeline-a-producer-acquire.md)　`FFPAAttnBwdDKDVSm90SplitD.load：producer_state_A … FFPAAttnBwdDKDVSm90SplitDD384.load：producer_state_A，extra_tx`

- [pipeline_A.producer_commit](call-pipeline-a-producer-commit.md)　`FFPAAttnBwdDKDVSm90SplitD.load：producer_state_A … FFPAAttnBwdDKDVSm90SplitDD384.load：producer_state_A`

- [pipeline_B.consumer_release](call-pipeline-b-consumer-release.md)　`FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block：consumer_state_B … FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block：consumer_stat`

- [pipeline_B.consumer_wait](call-pipeline-b-consumer-wait.md)　`FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block：consumer_state_B … FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block：consumer_stat`

- [pipeline_B.producer_acquire](call-pipeline-b-producer-acquire.md)　`FFPAAttnBwdDQSm90SplitD.load：producer_state_B … FFPAAttnBwdDQSm90SplitDD384.load：producer_state_B，extra_tx_c`

- [pipeline_B.producer_commit](call-pipeline-b-producer-commit.md)　`FFPAAttnBwdDQSm90SplitD.load：producer_state_B … FFPAAttnBwdDQSm90SplitDD384.load：producer_state_B`

- [pipeline_bitmask.consumer_release](call-pipeline-bitmask-consumer-release.md)　`FlashAttentionMLAForwardSm100.softmax_step：consumer_state_bitm`

- [pipeline_bitmask.consumer_wait](call-pipeline-bitmask-consumer-wait.md)　`FlashAttentionMLAForwardSm100.softmax_step：consumer_state_bitm`

- [pipeline_clc.consumer_release](call-pipeline-clc-consumer-release.md)　`dQdQvGemmKernel.kernel：clc_consumer_state`

- [pipeline_clc.consumer_wait](call-pipeline-clc-consumer-wait.md)　`dQdQvGemmKernel.kernel：clc_consumer_state`

- [pipeline_clc.producer_acquire](call-pipeline-clc-producer-acquire.md)　`dQdQvGemmKernel.kernel：clc_producer_state`

- [pipeline.CooperativeGroup（1）](call-pipeline-cooperativegroup-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：pipeline.Agent.Thread … CPDeltaRuleMNPrecomputeSm90.kernel：pipeline.Agent.Thread，256`

- [pipeline.CooperativeGroup（2）](call-pipeline-cooperativegroup-2.md)　`CPDeltaRuleMNPrecomputeSm90.kernel：pipeline.Agent.Thread，32 … MoEStaticKernel.kernel：pipeline.Agent.Thread，self.num_mma_wa`

- [pipeline.CooperativeGroup（3）](call-pipeline-cooperativegroup-3.md)　`NVFP4QuantizeTMAKernel.kernel：pipeline.Agent.Thread，1 … _FullyFusedDeltaRuleSm90.kernel：pipeline.Agent.Thread，NUM_AU`

- [pipeline.CooperativeGroup（4）](call-pipeline-cooperativegroup-4.md)　`_FullyFusedDeltaRuleSm90.kernel：pipeline.Agent.Thread，NUM_ST … make_thread_cooperative_group：pipeline.Agent.Thread，size`

- [pipeline_cpasync.consumer_wait](call-pipeline-cpasync-consumer-wait.md)　`FlashAttentionMLAForwardSm100.relay_inner：consumer_state … FlashAttentionSparseMLABackwardSm100.relay_inner：consumer_stat`

- [pipeline_dKV.consumer_release](call-pipeline-dkv-consumer-release.md)　`FlashAttentionBackwardSm100.epilogue_dKV：consumer_state_dKV … FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma：consumer_sta`

- [pipeline_dKV.consumer_wait](call-pipeline-dkv-consumer-wait.md)　`FlashAttentionBackwardSm100.epilogue_dKV：consumer_state_dKV … FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma：consumer_sta`

- [pipeline_dO.consumer_release](call-pipeline-do-consumer-release.md)　`FlashAttentionBackwardSm100.mma：consumer_state_dO … FlashAttentionSparseMLABackwardSm100.mma：consumer_state_dO`

- [pipeline_dO.consumer_wait](call-pipeline-do-consumer-wait.md)　`FlashAttentionBackwardSm100.mma：consumer_state_dO … FlashAttentionSparseMLABackwardSm100.mma：consumer_wait_state_d`

- [pipeline_dO.producer_acquire](call-pipeline-do-producer-acquire.md)　`FlashAttentionBackwardSm100.load：producer_state_O_Ot … produce_block_sparse_q_loads_bwd_sm100：producer_state_dO_dPsum`

- [pipeline_dO.producer_commit](call-pipeline-do-producer-commit.md)　`FlashAttentionBackwardSm100.load：producer_state_O_Ot … produce_block_sparse_q_loads_bwd_sm100：producer_state_dO_dPsum`

- [pipeline_dP.consumer_release](call-pipeline-dp-consumer-release.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_S_P_dP`

- [pipeline_dP.consumer_wait](call-pipeline-dp-consumer-wait.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_S_P_dP`

- [pipeline_dPsum.consumer_release](call-pipeline-dpsum-consumer-release.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_dPsum … FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_dPsum.consumer_wait](call-pipeline-dpsum-consumer-wait.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_dPsum … FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_dPsum.producer_acquire](call-pipeline-dpsum-producer-acquire.md)　`FlashAttentionBackwardSm100.load：producer_state_dO_dPsum … produce_block_sparse_q_loads_bwd_sm100：producer_state_dO_dPsum`

- [pipeline_dPt.consumer_release](call-pipeline-dpt-consumer-release.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_dPt.consumer_wait](call-pipeline-dpt-consumer-wait.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_dPt.producer_acquire](call-pipeline-dpt-producer-acquire.md)　`FlashAttentionSparseMLABackwardSm100.mma：producer_state_dPt`

- [pipeline_dPt.producer_commit](call-pipeline-dpt-producer-commit.md)　`FlashAttentionSparseMLABackwardSm100.mma：producer_state_dPt`

- [pipeline_dQ.consumer_release](call-pipeline-dq-consumer-release.md)　`FlashAttentionBackwardSm100.dQacc_reduce：dQ_consumer_state`

- [pipeline_dQ.consumer_wait](call-pipeline-dq-consumer-wait.md)　`FlashAttentionBackwardSm100.dQacc_reduce：dQ_consumer_state`

- [pipeline_dQ_dQv.consumer_release](call-pipeline-dq-dqv-consumer-release.md)　`dQdQvGemmKernel.kernel：acc_consumer_state`

- [pipeline_dQ_dQv.consumer_wait](call-pipeline-dq-dqv-consumer-wait.md)　`dQdQvGemmKernel.kernel：acc_consumer_state`

- [pipeline_dQ_dQv.producer_acquire](call-pipeline-dq-dqv-producer-acquire.md)　`dQdQvGemmKernel.kernel：producer_state_dQ_dQv`

- [pipeline_dQ_dQv.producer_commit](call-pipeline-dq-dqv-producer-commit.md)　`dQdQvGemmKernel.kernel：producer_state_dQ_dQv`

- [pipeline_dS.consumer_release](call-pipeline-ds-consumer-release.md)　`FlashAttentionBackwardSm100.mma：consumer_state_dS … dQdQvGemmKernel.kernel：consumer_state_dS`

- [pipeline_dS.consumer_wait](call-pipeline-ds-consumer-wait.md)　`FlashAttentionBackwardSm100.mma：consumer_state_dS … dQdQvGemmKernel.kernel：consumer_state_dS`

- [pipeline_dS.producer_acquire](call-pipeline-ds-producer-acquire.md)　`FlashAttentionBackwardSm100.compute_loop：producer_state_dS … dQdQvGemmKernel.kernel：producer_state_dS`

- [pipeline_dS.producer_commit](call-pipeline-ds-producer-commit.md)　`FlashAttentionBackwardSm100.compute_loop：producer_state_dS`

- [pipeline_dSt.consumer_release](call-pipeline-dst-consumer-release.md)　`FlashAttentionSparseMLABackwardSm100.mma：consumer_state_dSt`

- [pipeline_dSt.consumer_wait](call-pipeline-dst-consumer-wait.md)　`FlashAttentionSparseMLABackwardSm100.mma：consumer_state_dSt`

- [pipeline_dSt.producer_acquire](call-pipeline-dst-producer-acquire.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：producer_sta`

- [pipeline_dSt.producer_commit](call-pipeline-dst-producer-commit.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：producer_sta`

- [pipeline_dV.consumer_release](call-pipeline-dv-consumer-release.md)　`FlashAttentionSparseMLABackwardSm100.dVacc_store：consumer_stat`

- [pipeline_dV.consumer_wait](call-pipeline-dv-consumer-wait.md)　`FlashAttentionSparseMLABackwardSm100.dVacc_store：consumer_stat`

- [pipeline_dV_epi.consumer_release](call-pipeline-dv-epi-consumer-release.md)　`FlashAttentionSparseMLABackwardSm100.dVacc_store：consumer_stat`

- [pipeline_dV_epi.producer_acquire](call-pipeline-dv-epi-producer-acquire.md)　`FlashAttentionSparseMLABackwardSm100.load：producer_state_dV_ep`

- [pipeline_dV.producer_acquire](call-pipeline-dv-producer-acquire.md)　`FlashAttentionSparseMLABackwardSm100.mma：producer_acquire_stat`

- [pipeline_dV.producer_commit](call-pipeline-dv-producer-commit.md)　`FlashAttentionSparseMLABackwardSm100.mma：producer_state_dV`

- [pipeline_epi.producer_acquire](call-pipeline-epi-producer-acquire.md)　`调用未传显式数据参数`

- [pipeline_epi.producer_commit](call-pipeline-epi-producer-commit.md)　`调用未传显式数据参数`

- [pipeline_k.consumer_release](call-pipeline-k-consumer-release.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：k_consumer_state … FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap：smem`

- [pipeline_k.consumer_wait](call-pipeline-k-consumer-wait.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：k_consumer_state， … FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap：smem`

- [pipeline_k.producer_acquire](call-pipeline-k-producer-acquire.md)　`FFPAAttnFwdSm90SplitD.producer：k_producer_state … produce_block_sparse_loads：kv_producer_state`

- [pipeline_k.producer_commit](call-pipeline-k-producer-commit.md)　`FFPAAttnFwdSm90SplitD.producer：k_producer_state`

- [pipeline_Kt.consumer_release](call-pipeline-kt-consumer-release.md)　`FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block：consumer_state_Kt … FlashAttentionBackwardSm100.mma：consumer_state_Kt`

- [pipeline_Kt.consumer_wait](call-pipeline-kt-consumer-wait.md)　`FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block：consumer_state_Kt … FlashAttentionBackwardSm100.mma：consumer_state_Kt`

- [pipeline_Kt.producer_acquire](call-pipeline-kt-producer-acquire.md)　`FFPAAttnBwdDQSm90SplitD.load：producer_state_Kt … FlashAttentionBackwardSm100.load：producer_state_Kt`

- [pipeline_Kt.producer_commit](call-pipeline-kt-producer-commit.md)　`FFPAAttnBwdDQSm90SplitD.load：producer_state_Kt … FlashAttentionBackwardSm100.load：producer_state_Kt`

- [pipeline_kv.consumer_release](call-pipeline-kv-consumer-release.md)　`FlashAttentionForwardSm100.mma：mma_kv_consumer_state … FlashAttentionForwardSm100Simple.mma：mma_kv_release_state`

- [pipeline_kv.consumer_wait](call-pipeline-kv-consumer-wait.md)　`FlashAttentionForwardSm100.mma：mma_kv_consumer_state … FlashAttentionForwardSm100Simple.mma：mma_kv_consumer_state`

- [pipeline_kv.producer_acquire](call-pipeline-kv-producer-acquire.md)　`FlashAttentionForwardSm100.load_KV：producer_state，None=extra … FlashAttentionForwardSm100Simple.load_KV：producer_state，extr`

- [pipeline_kv.producer_commit](call-pipeline-kv-producer-commit.md)　`FlashAttentionForwardSm90.load_KV：producer_state`

- [pipeline_load_A.consumer_release](call-pipeline-load-a-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_A_consumer_state`

- [pipeline_load_A.consumer_wait](call-pipeline-load-a-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_A_consumer_state`

- [pipeline_load_A.producer_acquire](call-pipeline-load-a-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_A_producer_state`

- [pipeline_load_beta.consumer_release](call-pipeline-load-beta-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_beta_consumer_state`

- [pipeline_load_beta.consumer_wait](call-pipeline-load-beta-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_beta_consumer_state`

- [pipeline_load_beta.producer_acquire](call-pipeline-load-beta-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_beta_producer_state`

- [pipeline_load_beta.producer_commit](call-pipeline-load-beta-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_beta_producer_state`

- [pipeline_load_do.consumer_release](call-pipeline-load-do-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_do_consumer_state`

- [pipeline_load_do.consumer_wait](call-pipeline-load-do-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_do_consumer_state`

- [pipeline_load_do.producer_acquire](call-pipeline-load-do-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_do_producer_state`

- [pipeline_load_dv.consumer_release](call-pipeline-load-dv-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_dv_consumer_state`

- [pipeline_load_dv.consumer_wait](call-pipeline-load-dv-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_dv_consumer_state`

- [pipeline_load_dv.producer_acquire](call-pipeline-load-dv-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_dv_producer_state`

- [pipeline_load_g.consumer_release](call-pipeline-load-g-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_g_consumer_state … ChunkKdaBwdWyDqkgFused.kernel：load_g_store_consumer_state`

- [pipeline_load_g.consumer_wait](call-pipeline-load-g-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_g_consumer_state … ChunkKdaBwdWyDqkgFused.kernel：load_g_store_consumer_state`

- [pipeline_load_g.producer_acquire](call-pipeline-load-g-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_g_producer_state`

- [pipeline_load_k.consumer_release](call-pipeline-load-k-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_k_consumer_state`

- [pipeline_load_k.consumer_wait](call-pipeline-load-k-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_k_consumer_state`

- [pipeline_load_k.producer_acquire](call-pipeline-load-k-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_k_producer_state`

- [pipeline_load_kv_epi.consumer_release](call-pipeline-load-kv-epi-consumer-release.md)　`dQdQvGemmKernel.kernel：load_epi_consumer_state`

- [pipeline_load_kv_epi.consumer_wait](call-pipeline-load-kv-epi-consumer-wait.md)　`dQdQvGemmKernel.kernel：load_epi_consumer_state`

- [pipeline_load_kv_epi.producer_acquire](call-pipeline-load-kv-epi-producer-acquire.md)　`dQdQvGemmKernel.kernel：load_epi_producer_state`

- [pipeline_load_kv_epi.producer_commit](call-pipeline-load-kv-epi-producer-commit.md)　`dQdQvGemmKernel.kernel：load_epi_producer_state`

- [pipeline_load_q.consumer_release](call-pipeline-load-q-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_q_consumer_state`

- [pipeline_load_q.consumer_wait](call-pipeline-load-q-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_q_consumer_state`

- [pipeline_load_q.producer_acquire](call-pipeline-load-q-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_q_producer_state`

- [pipeline_load_vnew.consumer_release](call-pipeline-load-vnew-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_vnew_consumer_state`

- [pipeline_load_vnew.consumer_wait](call-pipeline-load-vnew-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_vnew_consumer_state`

- [pipeline_load_vnew.producer_acquire](call-pipeline-load-vnew-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：load_vnew_producer_state`

- [pipeline_LSE.consumer_release](call-pipeline-lse-consumer-release.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_LSE`

- [pipeline_LSE.consumer_wait](call-pipeline-lse-consumer-wait.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_LSE`

- [pipeline_LSE.producer_acquire](call-pipeline-lse-producer-acquire.md)　`FlashAttentionBackwardSm100.load：producer_state_LSE … produce_block_sparse_q_loads_bwd_sm100：producer_state_Q_LSE`

- [pipeline.make_pipeline_state（1）](call-pipeline-make-pipeline-state-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.kernel：pipeline.PipelineUserTy … CPDeltaRulePrefillSm90.run_cp_state_math_role：pipeline.Pipelin`

- [pipeline.make_pipeline_state（2）](call-pipeline-make-pipeline-state-2.md)　`CPDeltaRulePrefillSm90.run_cp_state_math_role：pipeline.Pipelin … FlashAttentionMLAForwardSm100.softmax_loop：Consumer，stages=s`

- [pipeline.make_pipeline_state（3）](call-pipeline-make-pipeline-state-3.md)　`FlashAttentionMLAForwardSm100.softmax_loop：Consumer，stages=s … SSDKernel._warp_pre_inter：pipeline.PipelineUserType.Producer，`

- [pipeline.make_pipeline_state（4）](call-pipeline-make-pipeline-state-4.md)　`SSDKernel._warp_pre_intra：pipeline.PipelineUserType.Consumer， … kernel：pipeline.PipelineUserType.Consumer，acc_stage`

- [pipeline.make_pipeline_state（5）](call-pipeline-make-pipeline-state-5.md)　`kernel：pipeline.PipelineUserType.Consumer，num_c_stage … kernel：pipeline.PipelineUserType.Producer，acc_stage`

- [pipeline_mma_dA.consumer_release](call-pipeline-mma-da-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA_consumer_state`

- [pipeline_mma_dA.consumer_wait](call-pipeline-mma-da-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA_consumer_state`

- [pipeline_mma_dA.producer_acquire](call-pipeline-mma-da-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA_producer_state`

- [pipeline_mma_dA.producer_commit](call-pipeline-mma-da-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA_producer_state`

- [pipeline_mma_dA2.consumer_release](call-pipeline-mma-da2-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA2_consumer_state`

- [pipeline_mma_dA2.consumer_wait](call-pipeline-mma-da2-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA2_consumer_state`

- [pipeline_mma_dA2.producer_acquire](call-pipeline-mma-da2-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA2_producer_state`

- [pipeline_mma_dA2.producer_commit](call-pipeline-mma-da2-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA2_producer_state`

- [pipeline_mma_dA3.consumer_release](call-pipeline-mma-da3-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA3_consumer_state`

- [pipeline_mma_dA3.consumer_wait](call-pipeline-mma-da3-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA3_consumer_state`

- [pipeline_mma_dA3.producer_acquire](call-pipeline-mma-da3-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA3_producer_state`

- [pipeline_mma_dA3.producer_commit](call-pipeline-mma-da3-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dA3_producer_state`

- [pipeline_mma_dk.consumer_release](call-pipeline-mma-dk-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dk_consumer_state`

- [pipeline_mma_dk.consumer_wait](call-pipeline-mma-dk-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dk_consumer_state`

- [pipeline_mma_dk.producer_acquire](call-pipeline-mma-dk-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dk_producer_state`

- [pipeline_mma_dk.producer_commit](call-pipeline-mma-dk-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dk_producer_state`

- [pipeline_mma_dkgb.consumer_release](call-pipeline-mma-dkgb-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dgkb_consumer_state`

- [pipeline_mma_dkgb.consumer_wait](call-pipeline-mma-dkgb-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dgkb_consumer_state`

- [pipeline_mma_dkgb.producer_acquire](call-pipeline-mma-dkgb-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dgkb_producer_state`

- [pipeline_mma_dkgb.producer_commit](call-pipeline-mma-dkgb-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dgkb_producer_state`

- [pipeline_mma_dq.consumer_release](call-pipeline-mma-dq-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dq_consumer_state`

- [pipeline_mma_dq.consumer_wait](call-pipeline-mma-dq-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dq_consumer_state`

- [pipeline_mma_dq.producer_acquire](call-pipeline-mma-dq-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dq_producer_state`

- [pipeline_mma_dq.producer_commit](call-pipeline-mma-dq-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dq_producer_state`

- [pipeline_mma_dvb.consumer_release](call-pipeline-mma-dvb-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dvb_consumer_state`

- [pipeline_mma_dvb.consumer_wait](call-pipeline-mma-dvb-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dvb_consumer_state`

- [pipeline_mma_dvb.producer_acquire](call-pipeline-mma-dvb-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dvb_producer_state`

- [pipeline_mma_dvb.producer_commit](call-pipeline-mma-dvb-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dvb_producer_state`

- [pipeline_mma_dw.consumer_release](call-pipeline-mma-dw-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dw_consumer_state`

- [pipeline_mma_dw.consumer_wait](call-pipeline-mma-dw-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dw_consumer_state`

- [pipeline_mma_dw.producer_acquire](call-pipeline-mma-dw-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dw_producer_state`

- [pipeline_mma_dw.producer_commit](call-pipeline-mma-dw-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：mma_dw_producer_state`

- [pipeline_mma.producer_acquire](call-pipeline-mma-producer-acquire.md)　`FlashAttentionMLAForwardSm100.cpasync_gather_load_KV：producer_ … FlashAttentionSparseMLABackwardSm100.cpasync_gather_load_KV：pr`

- [pipeline_mma.producer_commit](call-pipeline-mma-producer-commit.md)　`FlashAttentionMLAForwardSm100.relay_inner：producer_state … FlashAttentionSparseMLABackwardSm100.relay_inner：producer_stat`

- [pipeline_O0.consumer_release](call-pipeline-o0-consumer-release.md)　`FlashAttentionMLAForwardSm100.correction_loop：consumer_state_O`

- [pipeline_O1.consumer_release](call-pipeline-o1-consumer-release.md)　`FlashAttentionMLAForwardSm100.correction_loop：consumer_state_O`

- [pipeline_P.consumer_release](call-pipeline-p-consumer-release.md)　`FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block：pipeline_state_P_co … FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_P.consumer_wait](call-pipeline-p-consumer-wait.md)　`FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block：pipeline_state_P_co … FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_P.producer_acquire](call-pipeline-p-producer-acquire.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：pipeline_state_P_pr … FlashAttentionMLAForwardSm100.softmax_step：producer_state_P`

- [pipeline_P.producer_commit](call-pipeline-p-producer-commit.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：pipeline_state_P_pr … FlashAttentionMLAForwardSm100.softmax_step：producer_state_P`

- [pipeline.producer_acquire](call-pipeline-producer-acquire.md)　`GemmTmaBase.load_tma：producer_state，peek_empty_status`

- [pipeline.producer_commit](call-pipeline-producer-commit.md)　`GemmTmaBase.load_tma：producer_state`

- [pipeline_prologue_dA2.consumer_release](call-pipeline-prologue-da2-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA2_consumer_state`

- [pipeline_prologue_dA2.consumer_wait](call-pipeline-prologue-da2-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA2_consumer_state`

- [pipeline_prologue_dA2.producer_acquire](call-pipeline-prologue-da2-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA2_producer_state`

- [pipeline_prologue_dA2.producer_commit](call-pipeline-prologue-da2-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA2_producer_state`

- [pipeline_prologue_dA3.consumer_release](call-pipeline-prologue-da3-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA3_consumer_state`

- [pipeline_prologue_dA3.consumer_wait](call-pipeline-prologue-da3-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA3_consumer_state`

- [pipeline_prologue_dA3.producer_acquire](call-pipeline-prologue-da3-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA3_producer_state`

- [pipeline_prologue_dA3.producer_commit](call-pipeline-prologue-da3-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dA3_producer_state`

- [pipeline_prologue_dw.consumer_release](call-pipeline-prologue-dw-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dw_consumer_state`

- [pipeline_prologue_dw.consumer_wait](call-pipeline-prologue-dw-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dw_consumer_state`

- [pipeline_prologue_dw.producer_acquire](call-pipeline-prologue-dw-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dw_producer_state`

- [pipeline_prologue_dw.producer_commit](call-pipeline-prologue-dw-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_dw_producer_state`

- [pipeline_prologue_kg.consumer_release](call-pipeline-prologue-kg-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_kg_consumer_state`

- [pipeline_prologue_kg.consumer_wait](call-pipeline-prologue-kg-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_kg_consumer_state`

- [pipeline_prologue_kg.producer_acquire](call-pipeline-prologue-kg-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_kg_producer_state`

- [pipeline_prologue_kg.producer_commit](call-pipeline-prologue-kg-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：prologue_kg_producer_state`

- [pipeline_Pt.consumer_release](call-pipeline-pt-consumer-release.md)　`FlashAttentionSparseMLABackwardSm100.mma：consumer_state_Pt`

- [pipeline_Pt.consumer_wait](call-pipeline-pt-consumer-wait.md)　`FlashAttentionSparseMLABackwardSm100.mma：consumer_state_Pt`

- [pipeline_Pt.producer_acquire](call-pipeline-pt-producer-acquire.md)　`FlashAttentionSparseMLABackwardSm100.load：producer_state_P`

- [pipeline_Pt.producer_commit](call-pipeline-pt-producer-commit.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：producer_sta`

- [pipeline_q.consumer_release](call-pipeline-q-consumer-release.md)　`FFPAAttnFwdSm90SplitD.mma_wg1：q_consumer_state`

- [pipeline_q.consumer_wait](call-pipeline-q-consumer-wait.md)　`FFPAAttnFwdSm90SplitD.mma_wg1：q_consumer_state，pipeline_q.co`

- [pipeline_q.producer_acquire](call-pipeline-q-producer-acquire.md)　`FFPAAttnFwdSm90SplitD.producer：q_producer_state`

- [pipeline_q.producer_commit](call-pipeline-q-producer-commit.md)　`FFPAAttnFwdSm90SplitD.producer：q_producer_state`

- [pipeline_QdO.consumer_release](call-pipeline-qdo-consumer-release.md)　`FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block：consumer_state_Qd … FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block：consumer_stat`

- [pipeline_QdO.consumer_wait](call-pipeline-qdo-consumer-wait.md)　`FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block：consumer_state_Qd … FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block：consumer_stat`

- [pipeline_QdO.producer_acquire](call-pipeline-qdo-producer-acquire.md)　`FFPAAttnBwdDQSm90SplitD.load：producer_state_QdO … FFPAAttnBwdDQSm90SplitDD384.load：producer_state_QdO，extra_tx`

- [pipeline_QdO.producer_commit](call-pipeline-qdo-producer-commit.md)　`FFPAAttnBwdDQSm90SplitD.load：producer_state_QdO … FFPAAttnBwdDQSm90SplitDD384.load：producer_state_QdO`

- [pipeline_Qt.consumer_release](call-pipeline-qt-consumer-release.md)　`FlashAttentionBackwardSm100.mma：consumer_state_Qt`

- [pipeline_Qt.consumer_wait](call-pipeline-qt-consumer-wait.md)　`FlashAttentionBackwardSm100.mma：consumer_state_Qt`

- [pipeline_Qt.producer_acquire](call-pipeline-qt-producer-acquire.md)　`FlashAttentionBackwardSm100.load：producer_state_Q_Qt … FlashAttentionBackwardSm100.load：producer_state_Qt`

- [pipeline_Qt.producer_commit](call-pipeline-qt-producer-commit.md)　`FlashAttentionBackwardSm100.load：producer_state_Q_Qt … FlashAttentionBackwardSm100.load：producer_state_Qt`

- [pipeline_Qv.consumer_release](call-pipeline-qv-consumer-release.md)　`FlashAttentionMLAForwardSm100.mma：consumer_state_Qv`

- [pipeline_Qv.consumer_wait](call-pipeline-qv-consumer-wait.md)　`FlashAttentionMLAForwardSm100.mma：consumer_wait_state_Qv`

- [pipeline_S.consumer_release](call-pipeline-s-consumer-release.md)　`FlashAttentionMLAForwardSm100.softmax_step：consumer_state_S`

- [pipeline_S.consumer_wait](call-pipeline-s-consumer-wait.md)　`FlashAttentionMLAForwardSm100.softmax_step：consumer_state_S`

- [pipeline_S_P.consumer_release](call-pipeline-s-p-consumer-release.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_S_P_dP`

- [pipeline_S_P.consumer_wait](call-pipeline-s-p-consumer-wait.md)　`FlashAttentionBackwardSm100.compute_loop：consumer_state_S_P_dP`

- [pipeline_S.producer_acquire](call-pipeline-s-producer-acquire.md)　`FlashAttentionMLAForwardSm100.mma：producer_state_S`

- [pipeline_S.producer_commit](call-pipeline-s-producer-commit.md)　`FlashAttentionMLAForwardSm100.mma：producer_state_S`

- [pipeline_Scale.consumer_release](call-pipeline-scale-consumer-release.md)　`FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block：pipeline_state_Scal`

- [pipeline_Scale.consumer_wait](call-pipeline-scale-consumer-wait.md)　`FFPAAttnFwdSm90SplitD._mma_wg2_one_n_block：pipeline_state_Scal`

- [pipeline_Scale.producer_acquire](call-pipeline-scale-producer-acquire.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：pipeline_state_Scal`

- [pipeline_Scale.producer_commit](call-pipeline-scale-producer-commit.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：pipeline_state_Scal`

- [pipeline_scaleP.consumer_release](call-pipeline-scalep-consumer-release.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_scaleP.consumer_wait](call-pipeline-scalep-consumer-wait.md)　`FlashAttentionSparseMLABackwardSm100.compute_loop：consumer_sta`

- [pipeline_sm_stats.consumer_release](call-pipeline-sm-stats-consumer-release.md)　`FlashAttentionMLAForwardSm100.correction_loop：consumer_state_s`

- [pipeline_sm_stats.consumer_wait](call-pipeline-sm-stats-consumer-wait.md)　`FlashAttentionMLAForwardSm100.correction_loop：consumer_state_s`

- [pipeline_sm_stats.producer_acquire](call-pipeline-sm-stats-producer-acquire.md)　`FlashAttentionMLAForwardSm100.softmax_step：producer_state_sm_s`

- [pipeline_sm_stats.producer_commit](call-pipeline-sm-stats-producer-commit.md)　`FlashAttentionMLAForwardSm100.softmax_step：producer_state_sm_s`

- [pipeline_store_dg.consumer_release](call-pipeline-store-dg-consumer-release.md)　`ChunkKdaBwdWyDqkgFused.kernel：store_dg_consumer_state`

- [pipeline_store_dg.consumer_wait](call-pipeline-store-dg-consumer-wait.md)　`ChunkKdaBwdWyDqkgFused.kernel：store_dg_consumer_state`

- [pipeline_store_dg.producer_acquire](call-pipeline-store-dg-producer-acquire.md)　`ChunkKdaBwdWyDqkgFused.kernel：store_dg_producer_state`

- [pipeline_store_dg.producer_commit](call-pipeline-store-dg-producer-commit.md)　`ChunkKdaBwdWyDqkgFused.kernel：store_dg_producer_state`

- [pipeline_v.consumer_release](call-pipeline-v-consumer-release.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：v_consumer_state … FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap：smem`

- [pipeline_v.consumer_wait](call-pipeline-v-consumer-wait.md)　`FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block：v_consumer_state， … FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap：smem`

- [pipeline_v.producer_acquire](call-pipeline-v-producer-acquire.md)　`FFPAAttnFwdSm90SplitD.producer：v_producer_state … produce_block_sparse_loads：kv_producer_state_prev`

- [pipeline_v.producer_commit](call-pipeline-v-producer-commit.md)　`FFPAAttnFwdSm90SplitD.producer：v_producer_state`

- [pv_params.mma_o_pipeline.producer_acquire](call-pv-params-mma-o-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv：mma_o_prod`

- [pv_params.mma_o_pipeline.producer_commit](call-pv-params-mma-o-pipeline-producer-commit.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv：mma_o_prod`

- [pv_params.p_mma_pipeline.consumer_release](call-pv-params-p-mma-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv：p_mma_cons … BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv：p_mma_consu`

- [pv_params.p_mma_pipeline.consumer_wait](call-pv-params-p-mma-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv：p_mma_cons … BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv：p_mma_consu`

- [q_pipeline.consumer_release](call-q-pipeline-consumer-release.md)　`CPDeltaRulePrefillSm90.run_aux_loop_body：q_consumer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：q_consumer_state`

- [q_pipeline.consumer_wait](call-q-pipeline-consumer-wait.md)　`CPDeltaRulePrefillSm90.run_aux_loop_body：q_consumer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：q_consumer_state`

- [q_pipeline.producer_acquire](call-q-pipeline-producer-acquire.md)　`_FullyFusedDeltaRuleSm120.load_qkv_tma：q_producer_state … _FullyFusedDeltaRuleSm90.load_qkv_tma：q_producer_state`

- [q_pipeline.producer_commit](call-q-pipeline-producer-commit.md)　`_FullyFusedDeltaRuleSm120.load_qkv_tma：q_producer_state … _FullyFusedDeltaRuleSm90.load_qkv_tma：q_producer_state`

- [qk_params.mma_s_pipeline.producer_acquire](call-qk-params-mma-s-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk：mma_s_prod … BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk：mma_s_produ`

- [qk_params.mma_s_pipeline.producer_commit](call-qk-params-mma-s-pipeline-producer-commit.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk：mma_s_prod … BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk：mma_s_produ`

- [qk_pipeline.consumer_release](call-qk-pipeline-consumer-release.md)　`_FullyFusedDeltaRuleSm90.compute_loop_body：qk_consumer_state`

- [qk_pipeline.consumer_wait](call-qk-pipeline-consumer-wait.md)　`_FullyFusedDeltaRuleSm90.compute_loop_body：qk_consumer_state`

- [qk_pipeline.producer_acquire](call-qk-pipeline-producer-acquire.md)　`CPDeltaRulePrefillSm90.run_aux_loop_body：qk_producer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：qk_producer_state`

- [qk_pipeline.producer_commit](call-qk-pipeline-producer-commit.md)　`CPDeltaRulePrefillSm90.run_aux_loop_body：qk_producer_state … _FullyFusedDeltaRuleSm90.run_aux_loop_body：qk_producer_state`

- [self.clc.consumer_release](call-self-clc-consumer-release.md)　`SingleTileLPTScheduler.advance_to_next_work：loc=loc，ip=ip … Sm100FmhaClcDynamicTileScheduler.advance_to_next_work：loc=loc`

- [self.clc.consumer_wait](call-self-clc-consumer-wait.md)　`SingleTileLPTScheduler.advance_to_next_work：loc=loc，ip=ip … Sm100FmhaClcDynamicTileScheduler.advance_to_next_work：loc=loc`

- [self.consumer_release](call-self-consumer-release.md)　`_PipelineIndexPhaseMixin.consumer_release_w_index：state，loc=`

- [self.consumer_wait](call-self-consumer-wait.md)　`_PipelineIndexPhaseMixin.consumer_wait_w_index_phase：state，t`

- [self.pipeline_bitmask.producer_acquire](call-self-pipeline-bitmask-producer-acquire.md)　`CpasyncGatherKVManager.compute_bitmask：producer_state_bitmask`

- [self.pipeline_bitmask.producer_commit](call-self-pipeline-bitmask-producer-commit.md)　`CpasyncGatherKVManager.compute_bitmask：producer_state_bitmask`

- [self._pipeline.consumer_release](call-self-pipeline-consumer-release.md)　`ClcState.consumer_release：self._consumer_state，loc=loc，ip=`

- [self._pipeline.consumer_wait](call-self-pipeline-consumer-wait.md)　`ClcState.consumer_wait：self._consumer_state，loc=loc，ip=ip`

- [self._pipeline.producer_acquire](call-self-pipeline-producer-acquire.md)　`ClcState.prefetch_next_work：self._producer_state，loc=loc，i`

- [self.producer_acquire](call-self-producer-acquire.md)　`PipelineUmmaAsync.producer_tail.then_body：state … _PipelineIndexPhaseMixin.producer_acquire_w_index_phase：state`

- [self.producer_commit](call-self-producer-commit.md)　`_PipelineIndexPhaseMixin.producer_commit_w_index：state，loc=l`

- [self._scheduler_pipeline.consumer_release](call-self-scheduler-pipeline-consumer-release.md)　`TileScheduler.get_current_work：self._pipeline_state`

- [self._scheduler_pipeline.consumer_wait](call-self-scheduler-pipeline-consumer-wait.md)　`TileScheduler.get_current_work：self._pipeline_state`

- [self._scheduler_pipeline.producer_acquire](call-self-scheduler-pipeline-producer-acquire.md)　`TileScheduler.write_work_tile_to_smem：pipeline_state_producer`

- [self._scheduler_pipeline.producer_commit](call-self-scheduler-pipeline-producer-commit.md)　`TileScheduler.write_work_tile_to_smem：self._pipeline_state`

- [softmax_params.mma_s_pipeline.consumer_release](call-softmax-params-mma-s-pipeline-consumer-release.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.softmax：mma_s_con … BlackwellMultiHeadLatentAttentionForwardFP8.softmax：mma_s_cons`

- [softmax_params.mma_s_pipeline.consumer_wait](call-softmax-params-mma-s-pipeline-consumer-wait.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.softmax：mma_s_con … BlackwellMultiHeadLatentAttentionForwardFP8.softmax：mma_s_cons`

- [softmax_params.p_mma_pipeline.producer_acquire](call-softmax-params-p-mma-pipeline-producer-acquire.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.softmax：p_mma_pro … BlackwellMultiHeadLatentAttentionForwardFP8.softmax：p_mma_prod`

- [softmax_params.p_mma_pipeline.producer_commit](call-softmax-params-p-mma-pipeline-producer-commit.md)　`BlackwellMultiHeadLatentAttentionForwardFP16.softmax：p_mma_pro … BlackwellMultiHeadLatentAttentionForwardFP8.softmax：p_mma_prod`

- [t_pipeline.consumer_release](call-t-pipeline-consumer-release.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：t_consumer_state … CPDeltaRulePrefillSm90.run_aux_loop_body：t_consumer_state`

- [t_pipeline.consumer_wait](call-t-pipeline-consumer-wait.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：t_consumer_state … CPDeltaRulePrefillSm90.run_aux_loop_body：t_consumer_state`

- [t_pipeline.producer_acquire](call-t-pipeline-producer-acquire.md)　`CPDeltaRulePrefillSm90.load_t_tma：t_producer_state`

- [t_pipeline.producer_commit](call-t-pipeline-producer-commit.md)　`CPDeltaRulePrefillSm90.load_t_tma：t_producer_state`

- [tcgen05.make_tmem_copy（1）](call-tcgen05-make-tmem-copy-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute：tme … FlashAttentionForwardSm100Simple.softmax_loop：tmem_store_atom`

- [tcgen05.make_tmem_copy（2）](call-tcgen05-make-tmem-copy-2.md)　`FlashAttentionForwardSm100Simple.softmax_loop：tmem_store_scale … kernel：tmem_copy_atom，tCtAcc_epi[None, None, 0, 0]`

- [tcgen05.make_tmem_copy（3）](call-tcgen05-make-tmem-copy-3.md)　`kernel：tmem_copy_atom，tEPItAcc[None, None, 0, 0] … test_tmem_store_shapes：store_atom，tmem_tensor`

- [tensor_pipeline.producer_acquire](call-tensor-pipeline-producer-acquire.md)　`CPDeltaRuleFixupSm90.load_fixup_tma：tensor_producer_state … CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma：tensor_produ`

- [tensor_pipeline.producer_commit](call-tensor-pipeline-producer-commit.md)　`CPDeltaRuleFixupSm90.load_fixup_tma：tensor_producer_state … CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma：tensor_produ`

- [tile_info_pipeline.consumer_release](call-tile-info-pipeline-consumer-release.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：tile_info_ … Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [tile_info_pipeline.consumer_wait](call-tile-info-pipeline-consumer-wait.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：tile_info_ … Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [tile_info_pipeline.producer_acquire](call-tile-info-pipeline-producer-acquire.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：tile_info_ … Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [tile_info_pipeline.producer_commit](call-tile-info-pipeline-producer-commit.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel：tile_info_ … Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`

- [tma_p_pipeline.producer_acquire](call-tma-p-pipeline-producer-acquire.md)　`调用未传显式数据参数`

- [tma_p_pipeline.producer_commit](call-tma-p-pipeline-producer-commit.md)　`调用未传显式数据参数`

- [tma_pipeline.consumer_wait](call-tma-pipeline-consumer-wait.md)　`RMSNormBackward.kernel：consumer_state`

- [tma_pipeline.producer_acquire](call-tma-pipeline-producer-acquire.md)　`RMSNormBackward.kernel：producer_state`

- [tma_pipeline.producer_commit](call-tma-pipeline-producer-commit.md)　`RMSNormBackward.kernel：producer_state`

- [tma_store_pipeline.producer_acquire](call-tma-store-pipeline-producer-acquire.md)　`调用未传显式数据参数`

- [tma_store_pipeline.producer_commit](call-tma-store-pipeline-producer-commit.md)　`调用未传显式数据参数`

- [tma_y_pipeline.producer_acquire](call-tma-y-pipeline-producer-acquire.md)　`调用未传显式数据参数`

- [tma_y_pipeline.producer_commit](call-tma-y-pipeline-producer-commit.md)　`调用未传显式数据参数`

- [up_pipeline.consumer_release](call-up-pipeline-consumer-release.md)　`MoEDynamicKernel.kernel：up_cons_state … MoEStaticKernel.kernel：up_cons_state`

- [up_pipeline.consumer_wait](call-up-pipeline-consumer-wait.md)　`MoEDynamicKernel.kernel：up_cons_state，peek … MoEStaticKernel.kernel：up_cons_state，peek`

- [up_pipeline.producer_acquire](call-up-pipeline-producer-acquire.md)　`MoEDynamicKernel.kernel：up_prod_state … MoEStaticKernel.kernel：up_prod_state`

- [up_pipeline.producer_commit](call-up-pipeline-producer-commit.md)　`MoEDynamicKernel.kernel：up_prod_state … MoEStaticKernel.kernel：up_prod_state`

- [v_pipeline.consumer_release](call-v-pipeline-consumer-release.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：v_consumer_state … _FullyFusedDeltaRuleSm90.compute_loop_body：v_consumer_state`

- [v_pipeline.consumer_wait](call-v-pipeline-consumer-wait.md)　`CPDeltaRuleMNPrecomputeSm90.compute_loop_body：v_consumer_state … _FullyFusedDeltaRuleSm90.compute_loop_body：v_consumer_state`

- [v_pipeline.producer_acquire](call-v-pipeline-producer-acquire.md)　`_FullyFusedDeltaRuleSm120.load_qkv_tma：v_producer_state … _FullyFusedDeltaRuleSm90.load_qkv_tma：v_producer_state`

- [v_pipeline.producer_commit](call-v-pipeline-producer-commit.md)　`_FullyFusedDeltaRuleSm120.load_qkv_tma：v_producer_state … _FullyFusedDeltaRuleSm90.load_qkv_tma：v_producer_state`

- [x_pipeline.consumer_release](call-x-pipeline-consumer-release.md)　`SSDKernel._warp_epilog：x_consumer_state，pipeline.PipelineOp. … SSDKernel._warp_mma_intra：x_consumer_state，pipeline.Pipeline`

- [x_pipeline.consumer_wait](call-x-pipeline-consumer-wait.md)　`SSDKernel._warp_epilog：x_consumer_state，peek_rd_x_full_statu … SSDKernel._warp_mma_intra：x_consumer_state，peek_x_full_statu`

- [x_pipeline.producer_acquire](call-x-pipeline-producer-acquire.md)　`SSDKernel._warp_tma_x_deltas：x_producer_state，peek_x_empty_s`

<a id="category-9a9112e5e"></a>

## BLACKWELL 算法的实际操作数

- [BLACKWELL api · cute-dsl（1）](blackwell-api-additional-operands-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.__init__ … MoEStaticKernel.kernel`

- [BLACKWELL api · cute-dsl（2）](blackwell-api-additional-operands-2.md)　`MoEStaticKernel.kernel … silu_mul_16`

<a id="category-48e870b2a"></a>

## PORTABLE 算法的实际操作数

- [PORTABLE api · cute-dsl（1）](portable-api-additional-operands-1.md)　`AddRMSNormFP4QuantKernel.kernel … BlackwellMultiHeadLatentAttentionForwardFP8.softmax`

- [PORTABLE api · cute-dsl（2）](portable-api-additional-operands-2.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.softmax … FlashAttentionForwardCombine.kernel`

- [PORTABLE api · cute-dsl（3）](portable-api-additional-operands-3.md)　`GemmBase.epilogue … MLAComputeRole.softmax`

- [PORTABLE api · cute-dsl（4）](portable-api-additional-operands-4.md)　`MLAComputeRole.softmax … SoftmaxRole.run`

- [PORTABLE api · cute-dsl（5）](portable-api-additional-operands-5.md)　`SoftmaxRole.run … colvec_reduce_accumulate`

- [PORTABLE api · cute-dsl（6）](portable-api-additional-operands-6.md)　`colvec_reduce_accumulate … fadd_reduce`

- [PORTABLE api · cute-dsl（7）](portable-api-additional-operands-7.md)　`fadd_reduce … score_mod_stress_complex_arithmetic`

- [PORTABLE api · cute-dsl（8）](portable-api-additional-operands-8.md)　`score_mod_stress_complex_arithmetic … vec_multiply`

<a id="category-14ced4b88"></a>

## SM100 算法的实际操作数

- [SM100 api · cute-dsl（1）](sm100-api-additional-operands-1.md)　`BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__ … BlackwellFusedMultiHeadAttentionForward.correction_rescale`

- [SM100 api · cute-dsl（2）](sm100-api-additional-operands-2.md)　`BlackwellFusedMultiHeadAttentionForward.correction_rescale … FlashAttentionBackwardSm100.epilogue_dKV`

- [SM100 api · cute-dsl（3）](sm100-api-additional-operands-3.md)　`FlashAttentionBackwardSm100.epilogue_dKV … FlashAttentionForwardSm100.softmax_loop`

- [SM100 api · cute-dsl（4）](sm100-api-additional-operands-4.md)　`FlashAttentionForwardSm100.softmax_loop … GemmSm100.__call__`

- [SM100 api · cute-dsl（5）](sm100-api-additional-operands-5.md)　`GemmSm100.__init__ … make_smem_layout_atom_tma_gather_a`

<a id="category-9ceb6c40e"></a>

## SM120 算法的实际操作数

- [SM120 api · cute-dsl](sm120-api-additional-operands.md)　`GemmSm120.__init__ … GemmSm120.mma`

<a id="category-1cf5fd1de"></a>

## SM80 算法的实际操作数

- [SM80 api · cute-dsl](sm80-api-additional-operands.md)　`FFPAAttnBwdDKDVSm80SplitDGeneric.kernel … _ffpa_attn_forward_sm80`

<a id="category-7d38859d0"></a>

## SM90 算法的实际操作数

- [SM90 api · cute-dsl](sm90-api-additional-operands.md)　`FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls.SharedStorageD … _ffpa_attn_forward_sm90`

[返回CuTe DSL 的视图、stage 与分发 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
