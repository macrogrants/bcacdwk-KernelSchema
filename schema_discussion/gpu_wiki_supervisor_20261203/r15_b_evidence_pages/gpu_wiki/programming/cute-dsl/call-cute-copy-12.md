# cute.copy · 调用时的参数与作用域（12）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e90779e36839c6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_copy_s2t_sfa`，`tCsSFA_compact_s2t_staged`，`tCtSFA_compact_s2t`。 [dense_blockscaled_gemm_sm100.py 第 1230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1230)

<a id="args-8155c07d2530d5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_copy_s2t_sfb`，`tCsSFB_compact_s2t_staged`，`tCtSFB_compact_s2t`。 [dense_blockscaled_gemm_sm100.py 第 1235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1235)

<a id="args-e5cf81c8320092"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [dense_blockscaled_gemm_sm100.py 第 1443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1443)

<a id="args-322f304f04e994"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_a`，`tAgA_slice[None, ab_producer_state.count]`，`tAsA[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=a_full_mcast_mask`。 [dense_blockscaled_gemm_sm100.py 第 996 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L996)

<a id="args-9fb1eef8a1d7f5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_b`，`tBgB_slice[None, ab_producer_state.count]`，`tBsB[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=b_full_mcast_mask`。 [dense_blockscaled_gemm_sm100.py 第 1003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1003)

<a id="args-2a782719b2b5cc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, real_subtile_idx]`。 [dense_blockscaled_gemm_sm100.py 第 1488 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1488)

<a id="args-9f683590ccc32d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, subtile_idx]`。 [grouped_gemm_masked_blackwell.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2039)

<a id="args-05dc14e391c6fa"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfa`，`tAgSFA_slice[None, ab_producer_state.count]`，`tAsSFA[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=sfa_full_mcast_mask`。 [dense_blockscaled_gemm_sm100.py 第 1010 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1010)

<a id="args-fc82275d0a2840"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfb`，`tBgSFB_slice[None, ab_producer_state.count]`，`tBsSFB[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=sfb_full_mcast_mask`。 [dense_blockscaled_gemm_sm100.py 第 1017 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1017)

<a id="args-0a1763b7fcd566"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`topk_tiled_s2r`，`tSR_sTopk`，`topk_rRetiled`。 [grouped_gemm_masked_blackwell.py 第 1959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1959)

<a id="args-e5776d4bd7581f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_copy_s2t_sfa`，`tCsSFA_compact_s2t[s2t_stage_coord]`，`tCtSFA_compact_s2t`。 [dense_blockscaled_gemm_sm103.py 第 1232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1232)

<a id="args-0ae27be9b0c506"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_copy_s2t_sfb`，`tCsSFB_compact_s2t[s2t_stage_coord]`，`tCtSFB_compact_s2t`。 [dense_blockscaled_gemm_sm103.py 第 1237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1237)

<a id="args-378ee0920d05b5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_a`，`cute.group_modes(tAgA_slice[None, None, buffer, k_tile], 0, 2)`，`tAsA[None, ab_empty.index]`，`tma_bar_ptr=ab_empty.barrier`，`mcast_mask=a_full_mcast_mask`。 [dense_blockscaled_gemm_sm103.py 第 973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L973)

<a id="args-eb2da9652d1209"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_b`，`cute.group_modes(tBgB_slice[None, None, buffer, k_tile], 0, 2)`，`tBsB[None, ab_empty.index]`，`tma_bar_ptr=ab_empty.barrier`，`mcast_mask=b_full_mcast_mask`。 [dense_blockscaled_gemm_sm103.py 第 982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L982)

<a id="args-efc2a9bd688392"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfa`，`tAgSFA_compact`，`tAsSFA_compact[None, sf_empty.index]`，`tma_bar_ptr=sf_empty.barrier`，`mcast_mask=sfa_full_mcast_mask`。 [dense_blockscaled_gemm_sm103.py 第 1062 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1062)

<a id="args-4655aebae4e276"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfb`，`tBgSFB_compact`，`tBsSFB_compact[None, sf_empty.index]`，`tma_bar_ptr=sf_empty.barrier`，`mcast_mask=sfb_full_mcast_mask`。 [dense_blockscaled_gemm_sm103.py 第 1069 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1069)

<a id="args-0b602881b979c8"></a> `SoftmaxRole.run`：`tiled_tmem_store_vec`，`tTMEM_STORE_VECrS`，`tTMEM_STORE_VECtS`。 [softmax.py 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L699)

<a id="args-4b694167c85c82"></a> `SoftmaxRole.softmax_epilog`：`tiled_smem_store`，`tSMrO`，`tTMEM_LOADsO_i`。 [softmax.py 第 445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L445)

<a id="args-149da9fda4c9c2"></a> `SoftmaxRole.softmax_epilog`：`tiled_tmem_load`，`tTMEM_LOADtO_i`，`tTMrO`。 [softmax.py 第 436 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L436)

<a id="args-ec925b9cdd54c0"></a> `SoftmaxRole.step`：`tiled_tmem_load`，`tTMEM_LOADtS`，`tTMEM_LOADrS`。 [softmax.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L196)

<a id="args-7964b423bf0c45"></a> `SoftmaxRole.step`：`tiled_tmem_store`，`tTMEM_STORErS_x4`，`tTMEM_STOREtS_x4`。 [softmax.py 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L303)

<a id="args-912ddf9a82607a"></a> `SoftmaxRole.step`：`tiled_tmem_store_vec`，`tTMEM_STORE_VECrS`，`tTMEM_STORE_VECtS`。 [softmax.py 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L252)

<a id="args-10d4ea15215e8f"></a> `TileLoad.load_s2r`：`state.tiled_copy_s2r`，`state.tSR_sTile[None, None, None, stage_idx]`，`state.tSR_rTile`。 [epi_ops.py 第 688 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L688)

<a id="args-b876c36b9dd2b4"></a> `VecLoad.begin`：`thr_copy`，`tVgV[None, m]`，`tVsV[None, m]`，`pred=pred`。 [epi_ops.py 第 363 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L363)

<a id="args-2c072b608db096"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`tiled_load`，`thr_load.partition_S(sKK_inv)`，`tKKrKK_cv2`。 [delta_rule_sm120.py 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L249)

<a id="args-12638974ff25ce"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`tiled_store`，`tKKrKK_cv`，`tKKsKK`。 [delta_rule_sm120.py 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L233)

<a id="args-8a5076a013e716"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`tiled_store`，`tKKrKK_cv3`，`tKKsKK2`。 [delta_rule_sm120.py 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L264)

<a id="args-27dc71327b6ca7"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`kk_tiled_copy_A`，`tKKsA[None, None, None, k_stage]`，`tKKrA_cv`。 [delta_rule_sm120.py 第 902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L902)

<a id="args-72fe5ba845a2ee"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`kk_tiled_copy_B`，`tKKsB[None, None, None, k_stage]`，`tKKrB_cv`。 [delta_rule_sm120.py 第 903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L903)

<a id="args-27a0444a91fea2"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`kv_tiled_copy_B`，`tKVsK[None, None, None, k_stage]`，`tKVrK_cv`。 [delta_rule_sm120.py 第 1018 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1018)

<a id="args-3b960ca72c1224"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`newv_tiled_copy_B`，`tNewVsB`，`tNewVrB_cv`。 [delta_rule_sm120.py 第 980 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L980)

<a id="args-739017f5fa5824"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`o1_tiled_copy_B`，`tOsQ[None, None, None, q_stage]`，`tOrQ_cv`。 [delta_rule_sm120.py 第 947 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L947)

<a id="args-698d4c403fda35"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`o2_tiled_copy_B`，`tOsQK`，`tOrQK_cv`。 [delta_rule_sm120.py 第 990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L990)

<a id="args-ecee470fcda418"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`qk_tiled_copy_A`，`tQKsQ[None, None, None, q_stage]`，`tQKrQ_cv`。 [delta_rule_sm120.py 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L930)

<a id="args-76814f3a456d64"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`qk_tiled_copy_B`，`tQKsK[None, None, None, k_stage]`，`tQKrK_cv`。 [delta_rule_sm120.py 第 931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L931)

<a id="args-7ec8eb9313e815"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`sk_tiled_copy_B`，`tSKsK[None, None, None, k_stage]`，`tSKrK_cv`。 [delta_rule_sm120.py 第 961 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L961)

<a id="args-716337d3c4c96d"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`tma_atom_k`，`tKgK`，`tKsK`，`tma_bar_ptr=k_pipeline.producer_get_barrier(k_producer_state)`。 [delta_rule_sm120.py 第 506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L506)

<a id="args-14f0b19f4216a7"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`tma_atom_q`，`tQgQ`，`tQsQ`，`tma_bar_ptr=q_pipeline.producer_get_barrier(q_producer_state)`。 [delta_rule_sm120.py 第 531 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L531)

<a id="args-2d23fb46ddbc47"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`tma_atom_v`，`tVgV`，`tVsV`，`tma_bar_ptr=v_pipeline.producer_get_barrier(v_producer_state)`。 [delta_rule_sm120.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L556)

<a id="args-a85dc6ecb99706"></a> `_FullyFusedDeltaRuleSm120.o_store`：`o_tiled_copy_r2s`，`tOrO_cv`，`tOsO`。 [delta_rule_sm120.py 第 459 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L459)

<a id="args-e2838a71ddd0ec"></a> `_FullyFusedDeltaRuleSm120.qk_store`：`qk_tiled_copy`，`tQKrQK_cvt_cv`，`tQKsQK`。 [delta_rule_sm120.py 第 358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L358)

<a id="args-ec7f3b492b3e4a"></a> `_FullyFusedDeltaRuleSm120.sk_load_v`：`sk_tiled_copy_C`，`tSKsV[None, None, None, v_stage]`，`tSKrV_cv`。 [delta_rule_sm120.py 第 410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L410)

<a id="args-21daa6824eafcc"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`tiled_load`，`thr_load.partition_S(sKK_inv)`，`tKKrKK_cpy`。 [delta_rule_sm90.py 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L262)

<a id="args-884c0849895f24"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`tiled_store`，`tKKrKK_cvt`，`tKKsKK2`。 [delta_rule_sm90.py 第 276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L276)

<a id="args-442743e8f80a45"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`tiled_store`，`tKKrKK_inv`，`tKKsKK`。 [delta_rule_sm90.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L247)

<a id="args-3e42185a9fcf85"></a> `_FullyFusedDeltaRuleSm90.kv_load`：`tiled_copy_kv`，`tKVgKV`，`tKVrKV`。 [delta_rule_sm90.py 第 624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L624)

<a id="args-101524daf405c1"></a> `_FullyFusedDeltaRuleSm90.kv_store`：`tiled_copy_kv`，`tKVrKV`，`tKVgKV`。 [delta_rule_sm90.py 第 640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L640)

<a id="args-352fbbc0e2b651"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`tma_atom_k`，`tKgK`，`tKsK`，`tma_bar_ptr=k_pipeline.producer_get_barrier(k_producer_state)`。 [delta_rule_sm90.py 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L495)

<a id="args-a93b535bf24cb5"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`tma_atom_q`，`tQgQ`，`tQsQ`，`tma_bar_ptr=q_pipeline.producer_get_barrier(q_producer_state)`。 [delta_rule_sm90.py 第 520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L520)

<a id="args-df2a5f66242107"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`tma_atom_v`，`tVgV`，`tVsV`，`tma_bar_ptr=v_pipeline.producer_get_barrier(v_producer_state)`。 [delta_rule_sm90.py 第 545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L545)

<a id="args-d151cf011aff57"></a> `_FullyFusedDeltaRuleSm90.o_store`：`o_tiled_copy_r2s`，`tOrO_cv`，`tOsO`。 [delta_rule_sm90.py 第 448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L448)

<a id="args-857985254a1a1e"></a> `_FullyFusedDeltaRuleSm90.qk_store`：`qk_tiled_copy`，`tQKrQK_cvt_cv`，`tQKsQK`。 [delta_rule_sm90.py 第 347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L347)

<a id="args-1e890d943620d6"></a> `_FullyFusedDeltaRuleSm90.sk_load_v`：`sk_tiled_copy_C`，`tSKsV[None, None, None, v_stage]`，`tSKrV_cv`。 [delta_rule_sm90.py 第 399 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L399)

<a id="args-a430238a25310f"></a> `_Kernel.kernel`：`cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Float32)`，`tTR_rAcc`，`tTR_gC`。 [test_ptx_umma_masked.py 第 227 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L227)

<a id="args-95f4e413ec6e99"></a> `_Kernel.kernel`：`tiled_t2r`，`tTR_tAcc[None, None, None, 0]`，`tTR_rAcc`。 [test_ptx_umma_masked.py 第 221 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L221)

<a id="args-37ab8ae1ed2961"></a> `copy`：`copy_atom`，`src`，`dst`，`pred=pred`，`loc=loc`，`ip=ip`，`None=kwargs`。 [copy_utils.py 第 234 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L234)

<a id="args-5b96489234b290"></a> `cpasync_bulk_get_copy_fn.copy_bulk`：`atom`，`src[None, src_idx]`，`dst[None, dst_idx]`，`mbar_ptr=tma_bar_ptr`，`None=new_kwargs`，`None=kwargs`。 [copy_utils.py 第 961 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L961)

<a id="args-62ea8f6a689482"></a> `cpasync_bulk_get_copy_fn.copy_bulk_single_stage`：`atom`，`src`，`dst`，`mbar_ptr=tma_bar_ptr`，`None=new_kwargs`，`None=kwargs`。 [copy_utils.py 第 974 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L974)

<a id="args-3fb5d0190e3667"></a> `cvt_copy`：`atom`，`src`，`dst`，`pred=pred`，`loc=loc`，`ip=ip`，`None=kwargs`。 [copy_utils.py 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L32)

<a id="args-3ea8865b544a33"></a> `cvt_copy`：`tiled_copy`，`src`，`dst`，`pred=pred`，`loc=loc`，`ip=ip`，`None=kwargs`。 [copy_utils.py 第 135 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L135)

<a id="args-6ea070ea612cb7"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tiled_copy_c`，`tCsC[None, None, topk_idx, c_buffer]`，`tCrC`。 [flash_bwd_mla_dk_sm100.py 第 1119 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1119)

<a id="args-5a2c2cc3203ff1"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [flash_bwd_mla_dk_sm100.py 第 1103 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1103)

<a id="args-2dccafd712a7d9"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [flash_bwd_mla_dk_sm100.py 第 1090 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1090)

<a id="args-d378a5b98cd0f5"></a> `dKGemmKernel.kernel`：`tiled_copy_I`，`tIgI[None, None, m_tile + 1, token]`，`tIsI[None, None, sI_write_stage]`。 [flash_bwd_mla_dk_sm100.py 第 944 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L944)

<a id="args-2b82f7ab24e9d0"></a> `dKGemmKernel.kernel`：`tiled_copy_I`，`tIgI[None, None, m_tile, token]`，`tIsI[None, None, sI_write_stage]`。 [flash_bwd_mla_dk_sm100.py 第 932 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L932)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
