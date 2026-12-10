# cute.slice_ · 调用时的参数与作用域（3）

固定给定 mode 的坐标获得较低秩的视图。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0c9db356247f62"></a> `MoEMicroKernel.kernel`：`a_smem_staged`，`(None, None, 0)`。 [moe_micro_kernel.py 第 833 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L833)

<a id="args-8c6b811afc7ae7"></a> `MoEMicroKernel.kernel`：`b_smem_staged`，`(None, None, 0)`。 [moe_micro_kernel.py 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L834)

<a id="args-b048f1dd56d27d"></a> `MoEMicroKernel.kernel`：`cta_layout_mnk`，`(0, None, 0)`。 [moe_micro_kernel.py 第 1180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1180)

<a id="args-9482b87776e0ff"></a> `MoEMicroKernel.kernel`：`cta_layout_mnk`，`(None, 0, 0)`。 [moe_micro_kernel.py 第 1182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1182)

<a id="args-f5a07973557022"></a> `MoEMicroKernel.kernel`：`self.tile_shape_mnk`，`(0, None, None)`。 [moe_micro_kernel.py 第 1171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1171)

<a id="args-900618a1d1ab35"></a> `MoEMicroKernel.kernel`：`self.tile_shape_mnk`，`(None, 0, None)`。 [moe_micro_kernel.py 第 1440 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1440)

<a id="args-0cd5c714105a22"></a> `MoEMicroKernel.kernel`：`sfa_smem_staged`，`(None, None, 0)`。 [moe_micro_kernel.py 第 835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L835)

<a id="args-02eea6c885fc0b"></a> `MoEMicroKernel.kernel`：`sfb_smem_staged`，`(None, None, 0)`。 [moe_micro_kernel.py 第 836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L836)

<a id="args-11eb0ed9912386"></a> `MoEStaticKernel.kernel`：`a_smem_staged`，`(None, None, 0)`。 [moe_static_kernel.py 第 803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L803)

<a id="args-021f321af180e9"></a> `MoEStaticKernel.kernel`：`b_smem_staged`，`(None, None, 0)`。 [moe_static_kernel.py 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L804)

<a id="args-643e881e46fa28"></a> `MoEStaticKernel.kernel`：`cta_layout_mnk`，`(0, None, 0)`。 [moe_static_kernel.py 第 1129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1129)

<a id="args-f233aa39a7418b"></a> `MoEStaticKernel.kernel`：`cta_layout_mnk`，`(None, 0, 0)`。 [moe_static_kernel.py 第 1131 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1131)

<a id="args-65212543d7b44f"></a> `MoEStaticKernel.kernel`：`self.tile_shape_mnk`，`(0, None, None)`。 [moe_static_kernel.py 第 1120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1120)

<a id="args-f59fa8d4c7f2f6"></a> `MoEStaticKernel.kernel`：`self.tile_shape_mnk`，`(None, 0, None)`。 [moe_static_kernel.py 第 1372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1372)

<a id="args-2193b182b49940"></a> `MoEStaticKernel.kernel`：`sfa_smem_staged`，`(None, None, 0)`。 [moe_static_kernel.py 第 805 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L805)

<a id="args-bd839c9b1477eb"></a> `MoEStaticKernel.kernel`：`sfb_smem_staged`，`(None, None, 0)`。 [moe_static_kernel.py 第 806 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L806)

<a id="args-a02aa9b35dae64"></a> `PersistentDenseGemmKernel.__call__`：`self.a_smem_layout_staged`，`(None, None, None, 0)`。 [dense_gemm_persistent.py 第 464 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L464)

<a id="args-bacff1cda53508"></a> `PersistentDenseGemmKernel.__call__`：`self.b_smem_layout_staged`，`(None, None, None, 0)`。 [dense_gemm_persistent.py 第 481 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L481)

<a id="args-927b379970380e"></a> `PersistentDenseGemmKernel.__call__`：`self.c_smem_layout_staged`，`(None, None, 0)`。 [gemm_allreduce_two_shot.py 第 578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L578)

<a id="args-f314739b0c2f15"></a> `PersistentDenseGemmKernel._compute_grid`：`cta_tile_shape_mnk`，`(None, None, 0)`。 [dense_gemm_persistent.py 第 1073 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1073)

<a id="args-108444405705b2"></a> `PersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [dense_gemm_persistent.py 第 723 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L723)

<a id="args-443cc416a41af1"></a> `PersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [dense_gemm_persistent.py 第 736 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L736)

<a id="args-45dda40fb7b2a5"></a> `PersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(0, None, None)`。 [dense_gemm_persistent.py 第 699 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L699)

<a id="args-88219bfdae1f08"></a> `PersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(None, 0, None)`。 [dense_gemm_persistent.py 第 695 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L695)

<a id="args-9a98125bc645dc"></a> `PersistentDenseGemmKernel.kernel`：`self.mma_tiler`，`(None, None, 0)`。 [dense_gemm_persistent.py 第 703 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L703)

<a id="args-c8dadccc39ba92"></a> `PersistentDenseGemmKernel.kernel`：`tCgC_mc_slice_partitioned`，`((None, None), (rank_id, 0))`。 [gemm_allreduce_two_shot.py 第 1461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1461)

<a id="args-eb060f855f5f4f"></a> `SSDKernel.__call__`：`cute.make_identity_layout(cumsum_delta.shape)`，`(None, 0, 0, 0)`。 [ssd_kernel.py 第 490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L490)

<a id="args-6e14f5cd45661e"></a> `SSDKernel.__call__`：`cute.make_identity_layout(d.shape)`，`(None, 0)`。 [ssd_kernel.py 第 510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L510)

<a id="args-28518d66520596"></a> `SSDKernel.__call__`：`cute.make_identity_layout(delta.shape)`，`(None, 0, 0, 0)`。 [ssd_kernel.py 第 478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L478)

<a id="args-7198fa20153612"></a> `SSDKernel.__call__`：`cute.make_identity_layout(fstate.shape)`，`(None, None, 0, 0)`。 [ssd_kernel.py 第 552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L552)

<a id="args-3b4a35fe62fab5"></a> `SSDKernel.__call__`：`cute.make_identity_layout(init_states.shape)`，`(None, None, 0, 0)`。 [ssd_kernel.py 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L526)

<a id="args-6ac727a65ca141"></a> `SSDKernel.__call__`：`self.b_smem_layout`，`(None, None, None, 0)`。 [ssd_kernel.py 第 451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L451)

<a id="args-f93722a845247f"></a> `SSDKernel.__call__`：`self.c_smem_layout`，`(None, None, None, 0)`。 [ssd_kernel.py 第 467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L467)

<a id="args-15bc34a86ed75a"></a> `SSDKernel.__call__`：`self.cumsum_delta_linear_smem_layout`，`(None, 0)`。 [ssd_kernel.py 第 493 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L493)

<a id="args-68a5dd761ecf8c"></a> `SSDKernel.__call__`：`self.d_linear_smem_layout`，`(None, 0)`。 [ssd_kernel.py 第 511 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L511)

<a id="args-3e0ee24d5df704"></a> `SSDKernel.__call__`：`self.delta_linear_smem_layout`，`(None, 0)`。 [ssd_kernel.py 第 481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L481)

<a id="args-b79460d9bfd708"></a> `SSDKernel.__call__`：`self.p_smem_layout_load`，`(None, None, 0)`。 [ssd_kernel.py 第 529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L529)

<a id="args-7e3c66a7b4bbc2"></a> `SSDKernel.__call__`：`self.p_smem_layout_store`，`(None, None, 0)`。 [ssd_kernel.py 第 555 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L555)

<a id="args-a6646ed8ec7dfb"></a> `SSDKernel.__call__`：`self.x_smem_layout`，`(None, None, None, 0)`。 [ssd_kernel.py 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L435)

<a id="args-6757b9e1580334"></a> `SSDKernel.__call__`：`self.y_smem_layout`，`(None, None, 0)`。 [ssd_kernel.py 第 543 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L543)

<a id="args-3cc6a1c3c3c406"></a> `SSDKernel._setup_attributes`：`self.b_smem_layout`，`(None, None, None, 0)`。 [ssd_kernel.py 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L217)

<a id="args-f3f1e23ffbe9d0"></a> `SSDKernel._setup_attributes`：`self.c_smem_layout`，`(None, None, None, 0)`。 [ssd_kernel.py 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L262)

<a id="args-6f5321c816d2a8"></a> `SSDKernel._setup_attributes`：`self.cumsum_delta_linear_smem_layout`，`(None, 0)`。 [ssd_kernel.py 第 347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L347)

<a id="args-ee089028f84d45"></a> `SSDKernel._setup_attributes`：`self.d_linear_smem_layout`，`(None, 0)`。 [ssd_kernel.py 第 359 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L359)

<a id="args-0d632d70d472ba"></a> `SSDKernel._setup_attributes`：`self.delta_linear_smem_layout`，`(None, 0)`。 [ssd_kernel.py 第 338 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L338)

<a id="args-862fb1bbc932ce"></a> `SSDKernel._setup_attributes`：`self.p_smem_layout_load`，`(None, None, 0)`。 [ssd_kernel.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L319)

<a id="args-cc8e2ba906bd33"></a> `SSDKernel._setup_attributes`：`self.x_smem_layout`，`(None, None, None, 0)`。 [ssd_kernel.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L196)

<a id="args-8c7dc98ad85624"></a> `SSDKernel.epilog_smem_load_and_partition_x`：`tSR_sX.shape`，`(None, None, None, 0, 0, 0)`。 [ssd_kernel.py 第 4287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4287)

<a id="args-d219371c9a4ebb"></a> `SSDKernel.epilog_tma_partition_y`：`self.tile_shape_mnk_inter2`，`(None, None, 0)`。 [ssd_kernel.py 第 4256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4256)

<a id="args-8cbe337c79f98c"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`：`tBsB_s2r.shape`，`(None, None, None, 0)`。 [ssd_kernel.py 第 4026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4026)

<a id="args-e3a20e051e3181"></a> `SSDKernel.pre_intra_tmem_store_and_partition_q`：`thr_r2t_q.partition_S(tCrQ).shape`，`(None, None, None, None, 0)`。 [ssd_kernel.py 第 3933 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3933)

<a id="args-16542d69c8d0c3"></a> `SSDKernel.smem_load_and_partition_istate_state`：`tS2R_sP_state.shape`，`(None, None, None, 0)`。 [ssd_kernel.py 第 4131 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4131)

<a id="args-2ed972eb2a49c1"></a> `SSDKernel.smem_store_and_partition_p_state`：`tRS_sP_state.shape`，`(None, None, None, 0)`。 [ssd_kernel.py 第 4164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4164)

<a id="args-1a7f9af46cd79f"></a> `SSDKernel.smem_store_and_partition_p_y`：`tRS_sP_io.shape`，`(None, None, None, 0)`。 [ssd_kernel.py 第 4148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4148)

<a id="args-56444731a1770f"></a> `SSDKernel.tma_partition_for_mma_a_operand`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [ssd_kernel.py 第 3691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3691)

<a id="args-fb59739174c704"></a> `SSDKernel.tma_partition_for_mma_a_operand`：`self.tile_shape_mnk_intra1`，`(None, 0, None)`。 [ssd_kernel.py 第 3681 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3681)

<a id="args-8904926774cbac"></a> `SSDKernel.tma_partition_for_mma_b_operand`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [ssd_kernel.py 第 3652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3652)

<a id="args-6dd856efbb5328"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.a_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L728)

<a id="args-bbe64149cd0723"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.b_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 742 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L742)

<a id="args-daa97b1a39a922"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.sfa_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L756)

<a id="args-0541f77ee4d448"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.sfb_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L773)

<a id="args-10e0a856b6dfdc"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cluster_layout_sfb_vmnk`，`(0, None, 0, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1303)

<a id="args-8419b29924442e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1260)

<a id="args-fe45d1cb779a62"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1273 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1273)

<a id="args-cf9cb871b9eaa8"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`self.mma_tiler`，`(0, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1224)

[返回cute.slice_ 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
