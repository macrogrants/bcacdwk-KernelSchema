# BLACKWELL · 内核配置如何取值（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4f2057ae33c1f"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsQ` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L83)

<a id="rule-9e2299fbc28b0"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsQ` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L83)

<a id="rule-be664ca3eb136"></a> `GDNTileSchedulerParams.__init__`。分支 `total_tiles is None`。tile 配置 `self.total_tiles` 取 `num_seqs * self.num_o_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_tile_scheduler.py#L79)

<a id="rule-a8dd06ad944b7"></a> `GQATester`。数量 `NumReductionCTA` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L509)

<a id="rule-c1a95c7168e81"></a> `GQATester`。数量 `NumReductionCTA` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L465)

<a id="rule-5ddcde2d5a0ac"></a> `GQATester`。数量 `Num_Page_Idx_Per_Stage` 取 `8 * (CTA_kvL / Page_Size)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L507)

<a id="rule-4420cb012421f"></a> `GatedDeltaNetChunkedKernel`。数量 `num_tensormaps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L194)

<a id="rule-abf1545db90e1"></a> `GatedDeltaNetChunkedKernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L259)

<a id="rule-c7cadf34f88df"></a> `GatedDeltaNetChunkedKernel.__init__`。warp 配置 `self.epilogue_warp_id` 取 `11`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L239)

<a id="rule-4ffa88783cf10"></a> `GatedDeltaNetChunkedKernel.__init__`。warp 配置 `self.load_gate_beta_warp_id` 取 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L237)

<a id="rule-7e3f3267db906"></a> `GatedDeltaNetChunkedKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L235)

<a id="rule-d2a28e871911f"></a> `GatedDeltaNetChunkedKernel.__init__`。warp 配置 `self.tma_qkv_warp_id` 取 `9`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L236)

<a id="rule-e84483c36e552"></a> `GatedDeltaNetChunkedKernel.__init__`。参与组或分组 `self.compute_group_0_warp_ids` 取 `[0, 1, 2, 3]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L232)

<a id="rule-7ba2d41595d33"></a> `GatedDeltaNetChunkedKernel.__init__`。参与组或分组 `self.compute_group_1_warp_ids` 取 `[4, 5, 6, 7]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L234)

<a id="rule-078c516c918a8"></a> `GatedDeltaNetChunkedKernel.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L264)

<a id="rule-420c2ea83e156"></a> `GatedDeltaNetChunkedKernel._load_initial_state`。线程数 `num_threads_cg1` 取 `self.threads_per_warp * len(self.compute_group_1_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2953)

<a id="rule-2e2ccae7dd53e"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_ainv_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L302)

<a id="rule-7745dff1736dc"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_beta_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L308)

<a id="rule-cd105963710b7"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_gate_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L307)

<a id="rule-108fecb6ab9ad"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_group_order_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L305)

<a id="rule-adcbd959a6ddd"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_k_stages` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L300)

<a id="rule-c9691cb133acf"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_o_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L304)

<a id="rule-7da7b3fb964ec"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_q_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L299)

<a id="rule-7d2c8f109802c"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_qk_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L303)

<a id="rule-3ae80cbaaf2f0"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.smem_v_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L301)

<a id="rule-0039062d2a3cc"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.tmem_kv_acc_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L313)

<a id="rule-a355ef855be10"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.tmem_q_state_acc_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L314)

<a id="rule-ead105b418e00"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.tmem_shared_acc_stages` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L317)

<a id="rule-533b1f89c50c7"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.tmem_shared_inp_stages` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L316)

<a id="rule-d2e4c0d5261cc"></a> `GatedDeltaNetChunkedKernel._setup_attributes`。流水级数 `self.tmem_state_inp_stages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L315)

<a id="rule-122ce1b83c86c"></a> `GatedDeltaNetChunkedKernel._store_final_state`。线程数 `num_threads_cg1` 取 `self.threads_per_warp * len(self.compute_group_1_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3036)

<a id="rule-d9d47c698510a"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。warp 配置 `warp_id` 取 `cg0_tidx // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2491)

<a id="rule-d12059f9cfd33"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。尺寸 `sub_tile_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2315)

<a id="rule-c8023b0550067"></a> `GatedDeltaNetChunkedKernel.compute_group_0`。线程数 `num_threads_cg0` 取 `self.threads_per_warp * len(self.compute_group_0_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2280)

<a id="rule-5161ef15047a5"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。尺寸 `sub_tile_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3335)

<a id="rule-5a46c5edb1e27"></a> `GatedDeltaNetChunkedKernel.compute_group_1`。线程数 `num_threads_cg1` 取 `self.threads_per_warp * len(self.compute_group_1_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3155)

<a id="rule-c7b57b42d54f4"></a> `GatedDeltaNetChunkedKernel.mma_warp`。tile 配置 `cur_tiled_mma_qkv` 取 `tiled_mma_qkv if valid_state else tiled_mma_qkv_ss`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2170)

<a id="rule-b8243398e20ce"></a> `GatedDeltaNetChunkedKernel.transform_partitioned_tensor_layout`。几何形状 `new_shape` 取 `((shape[0][0], shape[1]), (shape[0][1], shape[2]), *shape[3:])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3672)

<a id="rule-02f792ff9f999"></a> `GatedDeltaNetChunkedKernel.transform_partitioned_tensor_layout`。步幅 `new_stride` 取 `((stride[0][0], stride[1]), (stride[0][1], stride[2]), *stride[3:])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3675)

<a id="rule-5af9fc3de0f9d"></a> `MaskedBatchedMatmulCuteDSL.__call__`。MMA 组织 `mma_permute_order` 取 `(3, 4, 1, 5, 2, 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3094)

<a id="rule-94aa25d76d7d9"></a> `MaskedBatchedMatmulCuteDSL.__call__`。几何形状 `mma_shape_a` 取 `(self._l, ceil_div(self._m, atom_m[0] * atom_m[1]), ceil_div(sf_k, atom_k), atom_m[0], atom_m[1], atom_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3078)

<a id="rule-e8669f15d67f2"></a> `MaskedBatchedMatmulCuteDSL.__call__`。几何形状 `mma_shape_b` 取 `(self._l, ceil_div(self._n, atom_m[0] * atom_m[1]), ceil_div(sf_k, atom_k), atom_m[0], atom_m[1], atom_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3086)

<a id="rule-63c133cfc1f38"></a> `MaskedBatchedMatmulCuteDSL.__call__`。分支 `非（cutlass.const_expr(self._is_combine_fusion)）`。屏障 `barrier_flag_local_tensor` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3067)

<a id="rule-90dfecf974861"></a> `MaskedBatchedMatmulCuteDSL.__call__`。分支 `非（cutlass.const_expr(self._is_combine_fusion)）`。屏障 `barrier_flag_multicast_tensor` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3068)

<a id="rule-1b8d029752f69"></a> `MaskedScheduler._get_current_work_for_linear_idx`。分支 `cutlass.const_expr(is_swap_ab)`。cluster 配置 `cur_cluster_coord` 取 `(current_work_linear_idx % num_tiles_n, current_work_linear_idx // num_tiles_n - self._accum_tile_m, self._current_batch_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L362)

<a id="rule-39ecf845b2e9c"></a> `MaskedScheduler._get_current_work_for_linear_idx`。分支 `非（cutlass.const_expr(is_swap_ab)）`。cluster 配置 `cur_cluster_coord` 取 `(current_work_linear_idx // num_tiles_n - self._accum_tile_m, current_work_linear_idx % num_tiles_n, self._current_batch_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L368)

<a id="rule-dc3bd3872e2af"></a> `MaskedScheduler.create`。cluster 配置 `cta_id_in_cluster` 取 `(Int32(bidx % params.cluster_shape_mn[0]), Int32(bidy % params.cluster_shape_mn[1]), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L270)

<a id="rule-6c2227c85dab2"></a> `MaskedScheduler.create`。cluster 配置 `num_persistent_clusters` 取 `cute.size(grid_dim, loc=loc, ip=ip) // cute.size(params.cluster_shape_mn, loc=loc, ip=ip)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L258)

<a id="rule-dd091a3d1cf17"></a> `PersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L284)

<a id="rule-889502874b40a"></a> `PersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L325)

<a id="rule-df89c13f21c82"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L337)

<a id="rule-248313c85fa3f"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.epilogue_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L294)

<a id="rule-cba4d01d6445e"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L295)

<a id="rule-8af2a67048341"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L338)

<a id="rule-a437ac40904ae"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L296)

<a id="rule-bdc60f0a1eb8a"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L339)

<a id="rule-3b7580ab59eb8"></a> `PersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L340)

<a id="rule-d15d4ed5351b9"></a> `PersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, *self.epilogue_warp_id))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L297)

<a id="rule-162659059b950"></a> `PersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1076)

<a id="rule-5eda8b01e23d9"></a> `PersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1473)

<a id="rule-097782a314be2"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L334)

<a id="rule-25605ce5c53c9"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L375)

<a id="rule-b2c1c9da31a21"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L335)

<a id="rule-b9c9a63158854"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L376)

<a id="rule-6c69bc9904b9c"></a> `PersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L340)

<a id="rule-a85dda4491eb1"></a> `PersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L381)

<a id="rule-b49cc6eb9e342"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `c_smem_layout` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L369)

<a id="rule-39f795ec9ea24"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `c_smem_layout` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L410)

<a id="rule-414f6f771ccfd"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L398)

<a id="rule-48df7b862ffc4"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L437)

<a id="rule-c20a9bc312b5b"></a> `PersistentDenseGemmKernel.check_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(self.mma_tiler_mn[0] // (2 if self.use_2cta_instrs else 1), self.mma_tiler_mn[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1311)

<a id="rule-0cf6a0938c4c5"></a> `PersistentDenseGemmKernel.check_tensor_alignment.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1287)

<a id="rule-93ac611450179"></a> `PersistentDenseGemmKernel.epilogue`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1285)

<a id="rule-873eee121cd62"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1162)

<a id="rule-41b62ef4975cb"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。tile 配置 `num_prev_subtiles` 取 `tile_sched.num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1192)

<a id="rule-523bde6ff79bc"></a> `PersistentDenseGemmKernel.is_valid_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(self.mma_tiler_mn[0] // (2 if self.use_2cta_instrs else 1), self.mma_tiler_mn[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1690)

<a id="rule-9d42a5c306eee"></a> `PersistentDenseGemmKernel.is_valid_tensor_alignment.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1664)

<a id="rule-ef0f1b50d65fc"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L577)

<a id="rule-67c0abeeb3a1e"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L632)

<a id="rule-b1db1b79dd87b"></a> `PersistentDenseGemmKernel.kernel`。屏障 `tmem_dealloc_barrier` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L641)

<a id="rule-48abeb0feff88"></a> `PersistentDenseGemmKernel.kernel`。屏障 `tmem_dealloc_barrier` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L696)

<a id="rule-325e621244d97"></a> `PersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilog_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L677)

<a id="rule-77a014a711dcc"></a> `PersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilogue_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L622)

<a id="rule-a800d623af61e"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L995)

<a id="rule-b1653f520737a"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L873)

<a id="rule-7807d79fa5d6c"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L955)

<a id="rule-d0866043ac431"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L789)

<a id="rule-27e3f0676df7d"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L838)

<a id="rule-c4a56970624ae"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id；self.prefetch_enabled；k_tile < k_tile_cnt - self.prefetch_dist`。tile 配置 `future_k_tile` 取 `handle.count + self.prefetch_dist`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L902)

<a id="rule-697a88246c5bc"></a> `PipelineTest`。块配置 `BlockSize` 取 `128 * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L179)

<a id="rule-291d5fd946736"></a> `PipelineTest`。块配置 `BlockSize` 取 `128 * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L184)

<a id="rule-a205d2cbd2b61"></a> `PipelineTest`。块配置 `BlockSize` 取 `128 * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L184)

<a id="rule-8dee5269a7bb5"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L178)

<a id="rule-d0c469d1d203b"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L183)

<a id="rule-6fa7c450d3058"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L183)

<a id="rule-a2d109067feaf"></a> `PipelineTmaAsyncMla`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/common/pipeline_mla.hpp#L224)

<a id="rule-cbcc29fd01df7"></a> `PipelineTmaAsyncMla`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/common/pipeline_mla.hpp#L52)

<a id="rule-5233693806ceb"></a> `PipelineTmaMultiConsumersAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/utils/pipeline.h#L190)

<a id="rule-b64a5add8b40f"></a> `PipelineTmaMultiConsumersAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/utils/pipeline.h#L52)

<a id="rule-2e96f797f891b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L666)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
