# SM100 · 内核配置如何取值（33）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-720001ee013d3"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L138)

<a id="rule-e9d26d2abc7e4"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L138)

<a id="rule-f32d65d8deaf7"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L131)

<a id="rule-3d0eecf519bfc"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L131)

<a id="rule-1e7b9fa41d06c"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L131)

<a id="rule-8922c319f1d1a"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L131)

<a id="rule-2ae476e462c62"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L131)

<a id="rule-6b9d9b264f675"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L128)

<a id="rule-ced6d151e3827"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L128)

<a id="rule-b826b95b5aa8e"></a> `GemmUniversal`。线程数 `NumTransformationThreads` 取 `CollectiveMainloop::NumTransformationThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L128)

<a id="rule-bcb741c65213e"></a> `KDAChunkwise.__call__`。tile 配置 `self.epi_tile` 取 `(self.vp_mma_tiler[0], self.vp_mma_tiler[1])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L592)

<a id="rule-46ce6d7eccc50"></a> `KDAChunkwise.__call__`。tile 配置 `self.qk_epi_tile` 取 `(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L593)

<a id="rule-3a7bf03bce992"></a> `KDAChunkwise.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L196)

<a id="rule-2b7efff3c09f6"></a> `KDAChunkwise.__init__`。tile 配置 `self.kk_mma_tiler` 取 `(C, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L177)

<a id="rule-ef811ca941f2e"></a> `KDAChunkwise.__init__`。tile 配置 `self.ks_mma_tiler` 取 `(D, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L187)

<a id="rule-5f39a3705cc18"></a> `KDAChunkwise.__init__`。tile 配置 `self.kv_mma_tiler` 取 `(D, D, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L182)

<a id="rule-dedfaeb633890"></a> `KDAChunkwise.__init__`。tile 配置 `self.mv_mma_tiler` 取 `(D, C, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L180)

<a id="rule-956aa47e019b2"></a> `KDAChunkwise.__init__`。tile 配置 `self.qk_kk_subchunk_mma_tiler` 取 `(SC, SC, BK_SC)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L191)

<a id="rule-fb31a11419eb2"></a> `KDAChunkwise.__init__`。tile 配置 `self.qk_mma_tiler_half` 取 `(C, C, HALF_D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L176)

<a id="rule-b912aa624cd02"></a> `KDAChunkwise.__init__`。tile 配置 `self.qk_mma_tiler` 取 `(C, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L174)

<a id="rule-0e99736aa3770"></a> `KDAChunkwise.__init__`。tile 配置 `self.sq_mma_tiler` 取 `(D, C, D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L186)

<a id="rule-34ebb5cfa3f24"></a> `KDAChunkwise.__init__`。tile 配置 `self.vp_mma_tiler` 取 `(D, C, C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L179)

<a id="rule-559e34bb7d94a"></a> `KDAChunkwise.__init__`。warp 配置 `self.cuda_subchunk_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L199)

<a id="rule-16d386c1e49b1"></a> `KDAChunkwise.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L198)

<a id="rule-069b54c569b58"></a> `KDAChunkwise.__init__`。warp 配置 `self.epilogue_warp_id` 取 `10`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L202)

<a id="rule-427ad63bd71b5"></a> `KDAChunkwise.__init__`。warp 配置 `self.load_beta_warp_id` 取 `11`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L205)

<a id="rule-e667c89841f9b"></a> `KDAChunkwise.__init__`。warp 配置 `self.load_warp_id` 取 `9`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L201)

<a id="rule-fbf8e42d19df1"></a> `KDAChunkwise.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L200)

<a id="rule-be2bc39cdfa6c"></a> `KDAChunkwise.__init__`。线程数 `self.cuda_core_subchunk_threads` 取 `self.threads_per_warp * len(self.cuda_subchunk_warp_ids)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L209)

<a id="rule-d037e3ee90e45"></a> `KDAChunkwise.__init__`。线程数 `self.cuda_core_threads` 取 `self.threads_per_warp * len(self.cuda_warp_ids)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L208)

<a id="rule-05e2b1fd30f63"></a> `KDAChunkwise.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L164)

<a id="rule-2590fb3c3cc4d"></a> `KDAChunkwise.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L207)

<a id="rule-76e8f41c76945"></a> `KDAChunkwise._setup_attributes`。缩放项 `self.q_k_scaled_stage` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L331)

<a id="rule-10f0cb0a8b1d2"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。tile 配置 `mma_tiler` 取 `(16, 16, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5143)

<a id="rule-f03c5f0a93f9e"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`。几何形状 `mma_atom_shape` 取 `(16, 8, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5142)

<a id="rule-119157ed49abd"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。tile 配置 `mma_tiler1` 取 `(16, 16, 32)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5277)

<a id="rule-ef79c288cf29b"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。tile 配置 `mma_tiler2` 取 `(16, 32, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5278)

<a id="rule-df81301a3f9a4"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。warp 配置 `warp_id_wg` 取 `cute.arch.warp_idx() % 4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5266)

<a id="rule-f14c5cb7c3f52"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`。几何形状 `mma_atom_shape` 取 `(16, 8, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5271)

<a id="rule-af2ce5effd0c2"></a> `KDAChunkwise.compute_diagonal_inverse_8x8`。块配置 `actual_block_base` 取 `block_id % 4 * 8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4921)

<a id="rule-5e6a7c197180b"></a> `KDAChunkwise.compute_diagonal_inverse_8x8`。缩放项 `row_scale` 取 `row[src_row] * cutlass.Float32(-1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4924)

<a id="rule-634133e54e30f"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`。几何形状 `mma_atom_shape` 取 `(16, 8, 8)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5006)

<a id="rule-6c6f91c353617"></a> `KDAChunkwise.kernel`。tile 配置 `kv_mma_tiler2` 取 `(self.kv_mma_tiler[0], self.kv_mma_tiler[1] // 2, self.kv_mma_tiler[2])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1460)

<a id="rule-d0fd5d607ab85"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids`。几何形状 `q_shape_half` 取 `(self.qk_mma_tiler_half[0], self.qk_mma_tiler_half[2])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2363)

<a id="rule-8272e8e4f2d53"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids`。几何形状 `shape_g` 取 `(Constant.C, Constant.D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2166)

<a id="rule-ff082991880ae"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids`。几何形状 `shape_k` 取 `(Constant.C, Constant.D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2219)

<a id="rule-55881aa431d68"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids`。几何形状 `shape_q` 取 `(Constant.C, Constant.D)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2200)

<a id="rule-c2f7efa4e344b"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids`。几何形状 `shape_v` 取 `(Constant.D, Constant.C)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2242)

<a id="rule-2224ba8f75660"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；非（warp_idx in self.cuda_warp_ids）；warp_idx in self.cuda_subchunk_warp_ids；cutlass.const_expr(self.safe_gate)`。tile 配置 `tiler_acc_qk_kk` 取 `(16, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3452)

<a id="rule-d280c41fbdf31"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；非（warp_idx in self.cuda_warp_ids）；warp_idx in self.cuda_subchunk_warp_ids；cutlass.const_expr(self.safe_gate)`。tile 配置 `tiler_subchunk_beta` 取 `(16,)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3437)

<a id="rule-6c3e0bfbe22ff"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；非（warp_idx in self.cuda_warp_ids）；warp_idx in self.cuda_subchunk_warp_ids；cutlass.const_expr(self.safe_gate)`。tile 配置 `tiler_subchunk_g` 取 `(16, (32, 2))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3435)

<a id="rule-da424cbec6aa2"></a> `KDAChunkwise.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；非（warp_idx in self.cuda_warp_ids）；warp_idx in self.cuda_subchunk_warp_ids；cutlass.const_expr(self.safe_gate)`。tile 配置 `tiler_subchunk_qk` 取 `(16, (64, 1))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3436)

<a id="rule-e2945d858cfa3"></a> `KDAChunkwise.make_s2r_partitions_prologue`。线程布局 `num_elements_per_thread` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5814)

<a id="rule-fa687ad2c6adc"></a> `KDAChunkwise.make_s2r_partitions_prologue`。线程数 `num_threads_per_col` 取 `128 // num_threads_per_row`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5817)

<a id="rule-23e7327c6a3cf"></a> `KDAChunkwise.make_s2r_partitions_prologue`。线程数 `num_threads_per_row` 取 `shape_x[1] // num_elements_per_thread`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5815)

<a id="rule-532676838e1a1"></a> `KDAChunkwise.make_s2r_partitions_v`。线程数 `num_threads_per_col` 取 `128 // num_threads_per_row`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5772)

<a id="rule-38e581603f1ef"></a> `KDAChunkwise.make_s2r_partitions_v`。线程数 `num_threads_per_row` 取 `shape_x[1] // num_elements_per_thread`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5770)

<a id="rule-673234a288ea5"></a> `KDAChunkwise.scale_M_inverse_with_beta`。线程布局 `num_elements_per_thread` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4831)

<a id="rule-540f778afdec2"></a> `KDAChunkwise.scale_M_inverse_with_beta`。线程数 `num_threads_per_col` 取 `128 // num_threads_per_row`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4834)

<a id="rule-db61720549425"></a> `KDAChunkwise.scale_M_inverse_with_beta`。线程数 `num_threads_per_row` 取 `shape_x[1] // num_elements_per_thread`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4832)

<a id="rule-bbd7420417ccf"></a> `KdaChunkFwdIntraKernelSm100`。寄存器数 `NumCudaCoreRegs` 取 `160`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L84)

<a id="rule-229993a26bb08"></a> `KdaChunkFwdIntraKernelSm100`。线程数 `NumCudaCoreThreads` 取 `256`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L77)

<a id="rule-03212459a2739"></a> `KdaChunkFwdIntraKernelSm100`。线程数 `NumInverseThreads` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L78)

<a id="rule-085fdc078a465"></a> `KdaChunkFwdIntraKernelSm100`。线程数 `NumLoadBetaThreads` 取 `64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L81)

<a id="rule-17adce81ea259"></a> `KdaChunkFwdIntraKernelSm100`。线程数 `NumLoadTmaThreads` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L80)

<a id="rule-e2ebbd2196d0b"></a> `KdaChunkFwdIntraKernelSm100`。线程数 `NumMmaThreads` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L79)

<a id="rule-7bec8ef51ab88"></a> `KdaChunkFwdIntraKernelSm100`。线程数 `NumTotalThreads` 取 `128 * 4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L76)

<a id="rule-37643f2f169b8"></a> `KdaChunkFwdIntraKernelSm100::operator()`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L120)

<a id="rule-0c34cd2b8b849"></a> `KdaChunkFwdIntraKernelSm100::operator()`。参与组或分组 `warpgroup_idx` 取 `cutlass::canonical_warp_group_idx()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L119)

<a id="rule-70e00c685de1d"></a> `KdaChunkFwdIntraMainloopSm100`。tile 配置 `SubTileT` 取 `16`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L54)

<a id="rule-ff2ba7015a3d3"></a> `KdaChunkFwdIntraMainloopSm100`。tile 配置 `TileK` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L57)

<a id="rule-160e146627464"></a> `KdaChunkFwdIntraMainloopSm100`。tile 配置 `TileT` 取 `64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L55)

<a id="rule-a9871277fc1a3"></a> `KdaChunkFwdIntraMainloopSm100`。流水级数 `StagesAcc` 取 `3`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L62)

<a id="rule-c3ba574a5275c"></a> `KdaChunkFwdIntraMainloopSm100`。流水级数 `StagesLoad` 取 `3`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L60)

<a id="rule-beb110ef4476f"></a> `KdaChunkFwdIntraMainloopSm100`。流水级数 `StagesMma` 取 `3`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L61)

<a id="rule-053cb9a4a6cf4"></a> `KdaChunkFwdIntraMainloopSm100`。线程数 `NumEpilogueThreads` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L184)

<a id="rule-7897205995276"></a> `KdaChunkFwdIntraMainloopSm100`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerStore`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L183)

<a id="rule-02a18e51ccb18"></a> `KdaChunkFwdIntraMainloopSm100::compute_cudacore_loop`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L313)

<a id="rule-33521763f7bac"></a> `KdaChunkFwdRecompWUKernelSm100`。线程数 `NumEpilogueThreads` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L87)

<a id="rule-e71f59bf0bdeb"></a> `KdaChunkFwdRecompWUKernelSm100`。线程数 `NumLoadAuxThreads` 取 `64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L90)

<a id="rule-e1fd3e075f82c"></a> `KdaChunkFwdRecompWUKernelSm100`。线程数 `NumLoadTmaThreads` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L89)

<a id="rule-1852eb3df6e0b"></a> `KdaChunkFwdRecompWUKernelSm100`。线程数 `NumMmaThreads` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L88)

<a id="rule-4a27e1d488e37"></a> `KdaChunkFwdRecompWUKernelSm100`。线程数 `NumPrologueThreads` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L86)

<a id="rule-bbf20ab247ed8"></a> `KdaChunkFwdRecompWUKernelSm100`。线程数 `NumTotalThreads` 取 `384`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L85)

<a id="rule-2bc4b1a81d83f"></a> `KdaChunkFwdRecompWUKernelSm100`。分支 `编译分支 CUDA_VERSION_CHECK >= 13000`。寄存器数 `NumEpilogueRegs` 取 `StoreQG ? 192 : 200`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L98)

<a id="rule-81c636a2b16e5"></a> `KdaChunkFwdRecompWUKernelSm100`。分支 `编译分支 CUDA_VERSION_CHECK >= 13000，前项的 else 分支`。寄存器数 `NumEpilogueRegs` 取 `StoreQG ? 208 : 200`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L101)

<a id="rule-64e692b7b7462"></a> `KdaChunkFwdRecompWUKernelSm100::operator()`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L142)

<a id="rule-31af28e399239"></a> `KdaChunkFwdRecompWUMainloopSm100`。tile 配置 `TileK` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L43)

<a id="rule-3daa134d8ae28"></a> `KdaChunkFwdRecompWUMainloopSm100`。tile 配置 `TileT` 取 `64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L41)

<a id="rule-86e40fa1342dc"></a> `KdaChunkFwdRecompWUMainloopSm100`。流水级数 `StagesA` 取 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L47)

<a id="rule-2c6f47c8e8843"></a> `KdaChunkFwdRecompWUMainloopSm100`。流水级数 `StagesLoadStore` 取 `2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L46)

<a id="rule-9f1c21c248520"></a> `KdaChunkFwdRecompWUMainloopSm100`。流水级数 `StagesMma` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L48)

<a id="rule-788e90548d8f6"></a> `KdaChunkFwdRecompWUMainloopSm100`。流水级数 `StagesQ` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L49)

<a id="rule-eb1336afa19d1"></a> `KdaChunkFwdRecompWUMainloopSm100`。线程数 `NumEpilogueThreads` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L132)

<a id="rule-6d074b9344d49"></a> `KdaChunkFwdRecompWUMainloopSm100`。线程数 `NumPrologueThreads` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L131)

<a id="rule-d8622beebf3f3"></a> `KdaChunkFwdRecompWUMainloopSm100`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerStore`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L130)

<a id="rule-4ec38914bf523"></a> `KernelTemplate`。尺寸 `QUANT_TILE_SIZE` 取 `MODEL_TYPE == ModelType::V32 ? 128 : 64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L38)

<a id="rule-3a2f5b832e92c"></a> `KernelTemplate`。步幅 `TMA_K_STRIDE_FOR_DECODING` 取 `D_NOPE + 2*D_ROPE`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L67)

<a id="rule-f370c24812be2"></a> `KernelTemplate`。步幅 `TMA_K_STRIDE` 取 `MODEL_TYPE == ModelType::V32 ? D_NOPE+2*D_ROPE+4*(D_NOPE/QUANT_TILE_SIZE) : D_NOPE+2*D_ROPE`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L41)

<a id="rule-7bb0ca00657a7"></a> `KernelTemplate`。线程数 `NUM_THREADS` 取 `128*3`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L49)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
