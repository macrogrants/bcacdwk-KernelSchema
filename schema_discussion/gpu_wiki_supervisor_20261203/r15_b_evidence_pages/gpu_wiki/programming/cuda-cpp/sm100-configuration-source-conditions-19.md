# SM100 · 内核配置如何取值（19）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1d84ec62265fe"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L275)

<a id="rule-6d4853176ed9c"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L345)

<a id="rule-33d9e9886f0b6"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L274)

<a id="rule-f93c838ea4012"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L273)

<a id="rule-758742eb6795a"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L268)

<a id="rule-cf4f6deed72f1"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L273)

<a id="rule-ada495e003826"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L274)

<a id="rule-936c74eab5787"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L286)

<a id="rule-8732031c409e5"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L287)

<a id="rule-7fc23cb74edf4"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L286)

<a id="rule-d1a8771d1bec6"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L286)

<a id="rule-4ea286c4be3c9"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L236)

<a id="rule-d32c5ab608e64"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L235)

<a id="rule-f077a2da9e45b"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L235)

<a id="rule-eaf3a006cd331"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L257)

<a id="rule-755eda49ebedd"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L256)

<a id="rule-834fef31e7701"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L257)

<a id="rule-ef8da9522c9fc"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L257)

<a id="rule-a066db82e9ba6"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L256)

<a id="rule-e40108f424038"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L256)

<a id="rule-3ccf90aca257b"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L257)

<a id="rule-c3f6842c638db"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L256)

<a id="rule-ac47fe8529e1c"></a> `::to_underlying_arguments`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L428)

<a id="rule-a74f089158c3c"></a> `::transform`。块配置 `K_BLOCK_MAX` 取 `size<3>(tArA)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1002)

<a id="rule-85879cd6c354a"></a> `::transform`。块配置 `K_BLOCK_MAX` 取 `size<3>(tArA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1004)

<a id="rule-db276f4b1498d"></a> `::transform`。块配置 `K_BLOCK_MAX` 取 `size<3>(tArA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1005)

<a id="rule-191fdf7d6a443"></a> `::transform`。块配置 `K_BLOCK_MAX` 取 `size<3>(tArA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1002)

<a id="rule-8b21a4a9f69f3"></a> `::warpgroup_reg_reconfig`。参与组或分组 `MaxWarpGroupsPerBlock` 取 `ceil_div(MaxThreadsPerBlock, NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L422)

<a id="rule-6b82f4126a0b8"></a> `::warpgroup_reg_reconfig`。参与组或分组 `MaxWarpGroupsPerBlock` 取 `ceil_div(MaxThreadsPerBlock, NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L398)

<a id="rule-56c8fb5aad0a0"></a> `::warpgroup_reg_reconfig`。参与组或分组 `MaxWarpGroupsPerBlock` 取 `ceil_div(MaxThreadsPerBlock, NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L422)

<a id="rule-b2e4200311f66"></a> `::warpgroup_reg_reconfig`。参与组或分组 `MaxWarpGroupsPerBlock` 取 `ceil_div(MaxThreadsPerBlock, NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L398)

<a id="rule-1c90894d48c0d"></a> `::warpgroup_reg_reconfig`。线程布局 `NumRegsPerThread` 取 `(512 / MaxWarpGroupsPerBlock) / 8 * 8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L423)

<a id="rule-d88fbcefe196b"></a> `::warpgroup_reg_reconfig`。线程布局 `NumRegsPerThread` 取 `(512 / MaxWarpGroupsPerBlock) / 8 * 8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L399)

<a id="rule-a8bc130c995ac"></a> `::warpgroup_reg_reconfig`。线程布局 `NumRegsPerThread` 取 `(512 / MaxWarpGroupsPerBlock) / 8 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L423)

<a id="rule-db88781a7414f"></a> `::warpgroup_reg_reconfig`。线程布局 `NumRegsPerThread` 取 `(512 / MaxWarpGroupsPerBlock) / 8 * 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L399)

<a id="rule-4963698260b3f"></a> `CausalIndividualTileScheduler`。tile 配置 `TileH` 取 `8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_causal_tile_scheduler.hpp#L48)

<a id="rule-6443647bbfcc0"></a> `CausalIndividualTileScheduler`。tile 配置 `TileQ` 取 `16`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_causal_tile_scheduler.hpp#L47)

<a id="rule-a16a8bf1521d7"></a> `CausalIndividualTileScheduler`。尺寸 `TileSize` 取 `TileQ * TileH`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_causal_tile_scheduler.hpp#L49)

<a id="rule-f2403c5dfdb1c"></a> `CausalIndividualTileScheduler::get_block_coord`。块配置 `block_idx` 取 `blockIdx.y * gridDim.x + blockIdx.x`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_causal_tile_scheduler.hpp#L90)

<a id="rule-d81a266f21477"></a> `CausalIndividualTileScheduler::to_underlying_arguments`。tile 配置 `tile_max_q` 取 `grid.y / TileQ * TileQ`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_causal_tile_scheduler.hpp#L74)

<a id="rule-4e5598a248929"></a> `CausalIndividualTileScheduler::to_underlying_arguments`。计数 `tile_col_count` 取 `grid.x / TileH`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_causal_tile_scheduler.hpp#L73)

<a id="rule-4b547d458c666"></a> `ChunkDeltaRuleFwdH.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L150)

<a id="rule-6ac3fd47a99a3"></a> `ChunkDeltaRuleFwdH.__init__`。tile 配置 `self.kv_mma_tiler` 取 `(self.BV, self.BK, self.BT)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L141)

<a id="rule-7462d1d35e626"></a> `ChunkDeltaRuleFwdH.__init__`。tile 配置 `self.wh_mma_tiler` 取 `(self.BV, self.BT, self.BK)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L139)

<a id="rule-984c7f7522b81"></a> `ChunkDeltaRuleFwdH.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L124)

<a id="rule-dc4c748f02d37"></a> `ChunkDeltaRuleFwdH.__init__`。warp 配置 `self.empty_warp_id` 取 `7`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L128)

<a id="rule-2327f15128afb"></a> `ChunkDeltaRuleFwdH.__init__`。warp 配置 `self.load_warp_id` 取 `5`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L126)

<a id="rule-d4290c8d8ca93"></a> `ChunkDeltaRuleFwdH.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L125)

<a id="rule-d0dd76e623a5c"></a> `ChunkDeltaRuleFwdH.__init__`。warp 配置 `self.store_warp_id` 取 `6`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L127)

<a id="rule-2e21d28e728b8"></a> `ChunkDeltaRuleFwdH.__init__`。寄存器数 `self.num_regs_cuda` 取 `232`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L134)

<a id="rule-d855508645317"></a> `ChunkDeltaRuleFwdH.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * 8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L136)

<a id="rule-6d7b42b79aabe"></a> `ChunkDeltaRuleFwdH.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L123)

<a id="rule-38e667feaaa61"></a> `ChunkDeltaRuleFwdH._compute_grid`。tile 配置 `num_v_tiles` 取 `(V + self.BV - 1) // self.BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L207)

<a id="rule-f265dca7d8b8d"></a> `ChunkDeltaRuleFwdH.kernel`。分支 `cutlass.const_expr(self.is_varlen)`。tile 配置 `num_v_tiles` 取 `(V + self.BV - 1) // self.BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L841)

<a id="rule-13000de56e826"></a> `ChunkDeltaRuleFwdH.kernel`。分支 `warp_idx == self.load_warp_id；cutlass.const_expr(self.is_varlen)`。tile 配置 `v_tile_idx` 取 `work_idx % num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L921)

<a id="rule-5a76503bbb831"></a> `ChunkDeltaRuleFwdH.kernel`。分支 `非（warp_idx == self.load_warp_id）；warp_idx == self.mma_warp_id；cutlass.const_expr(self.is_varlen)`。MMA 组织 `bidx_mma` 取 `work_idx // num_v_tiles // HV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1104)

<a id="rule-23cb48de55fe3"></a> `ChunkDeltaRuleFwdH.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx in self.cuda_warp_ids；cutlass.const_expr(self.is_varlen)`。tile 配置 `v_tile_idx` 取 `work_idx % num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1295)

<a id="rule-20576c3d75e42"></a> `ChunkDeltaRuleFwdH.kernel`。分支 `非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；非（warp_idx in self.cuda_warp_ids）；warp_idx == self.store_warp_id；cutlass.const_expr(self.is_varlen)`。tile 配置 `v_tile_idx` 取 `work_idx % num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1510)

<a id="rule-86623a8a753c5"></a> `ChunkGlaFwdO.__call__`。分支 `非（cutlass.const_expr(self.is_varlen)）`。tile 配置 `gmem_tiled_copy_o` 取 `None`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L607)

<a id="rule-38b0298b05932"></a> `ChunkGlaFwdO.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L154)

<a id="rule-cc15be8740c00"></a> `ChunkGlaFwdO.__init__`。tile 配置 `self.av_mma_tiler` 取 `(self.BT, self.BV, self.BT)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L193)

<a id="rule-ea73cfd496e3f"></a> `ChunkGlaFwdO.__init__`。tile 配置 `self.num_k_tiles` 取 `(head_dim_k + BK - 1) // BK`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L158)

<a id="rule-58d8a77d556ab"></a> `ChunkGlaFwdO.__init__`。tile 配置 `self.qh_mma_tiler` 取 `(self.BT, self.BV, self.BK)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L191)

<a id="rule-a2a02523db2fc"></a> `ChunkGlaFwdO.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L141)

<a id="rule-fdf97e118f162"></a> `ChunkGlaFwdO.__init__`。warp 配置 `self.empty_warp_id` 取 `7`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L145)

<a id="rule-2c73739d06312"></a> `ChunkGlaFwdO.__init__`。warp 配置 `self.load_warp_id` 取 `5`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L143)

<a id="rule-cff8fa299d561"></a> `ChunkGlaFwdO.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L142)

<a id="rule-b29c746d85730"></a> `ChunkGlaFwdO.__init__`。warp 配置 `self.store_warp_id` 取 `6`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L144)

<a id="rule-e40a6c0bd92c3"></a> `ChunkGlaFwdO.__init__`。寄存器数 `self.num_regs_cuda` 取 `208`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L150)

<a id="rule-8157e4e682ef9"></a> `ChunkGlaFwdO.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * 8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L146)

<a id="rule-0e331dd743775"></a> `ChunkGlaFwdO.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L140)

<a id="rule-b4cff16dc5581"></a> `ChunkGlaFwdO.__init__`。分支 `self.persistent`。寄存器数 `self.num_regs_cuda` 取 `256`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L180)

<a id="rule-85711c294e285"></a> `ChunkGlaFwdO._compute_grid`。tile 配置 `num_v_tiles` 取 `(V + self.BV - 1) // self.BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L203)

<a id="rule-f1d1ae803db94"></a> `ChunkGlaFwdO.kernel`。tile 配置 `num_v_tiles` 取 `(V + self.BV - 1) // self.BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L690)

<a id="rule-9c87a437067ad"></a> `ChunkGlaFwdO.kernel`。线程数 `num_cuda_threads` 取 `self.threads_per_warp * len(self.cuda_warp_ids)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L785)

<a id="rule-a6f6cfd109eb6"></a> `ChunkKdaBwdWyDqkgFused.__init__`。MMA 组织 `self.mma_stage` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L418)

<a id="rule-604be2a739b03"></a> `ChunkKdaBwdWyDqkgFused.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L406)

<a id="rule-51b7e56ee9e58"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.dA_vloop_tiler` 取 `(self.BT, self.BT, self.BV)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L429)

<a id="rule-751f84729aaf3"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.dApost_tiler` 取 `(self.BT, self.BT, self.BT)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L443)

<a id="rule-a3b5295f0036e"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.dvb_tiler` 取 `(self.BT, self.BV, self.BT)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L432)

<a id="rule-f74bb6fb54efa"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.kloop_dA_tiler` 取 `(self.BT, self.BT, self.BK)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L436)

<a id="rule-c447790dc7246"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.kloop_dkgb_tiler` 取 `(self.BT, self.BK, self.BT)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L438)

<a id="rule-48f986776530c"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.num_k_tiles` 取 `(head_dim_k + self.BK - 1) // self.BK`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L410)

<a id="rule-7f623d7ce0c5b"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.num_v_tiles` 取 `(head_dim_v + self.BV - 1) // self.BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L411)

<a id="rule-e8bae4203ae6d"></a> `ChunkKdaBwdWyDqkgFused.__init__`。tile 配置 `self.vloop_gemm_tiler` 取 `(self.BT, self.BK, self.BV)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L425)

<a id="rule-0745c1bfa03ad"></a> `ChunkKdaBwdWyDqkgFused.__init__`。warp 配置 `self.aux_warp_ids` 取 `(10, 11)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L399)

<a id="rule-51b6c3c17e50e"></a> `ChunkKdaBwdWyDqkgFused.__init__`。warp 配置 `self.cuda2_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L396)

<a id="rule-bd0eda44cc11f"></a> `ChunkKdaBwdWyDqkgFused.__init__`。warp 配置 `self.cuda_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L395)

<a id="rule-ec8325e5c3165"></a> `ChunkKdaBwdWyDqkgFused.__init__`。warp 配置 `self.load_warp_id` 取 `9`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L398)

<a id="rule-3c5eec2cfd2ba"></a> `ChunkKdaBwdWyDqkgFused.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L397)

<a id="rule-cf08d2e379809"></a> `ChunkKdaBwdWyDqkgFused.__init__`。寄存器数 `self.num_regs_cuda` 取 `208`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L402)

<a id="rule-e703a0510dc0c"></a> `ChunkKdaBwdWyDqkgFused.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * 12`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L400)

<a id="rule-f4459b9cb9f9a"></a> `ChunkKdaBwdWyDqkgFused.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L394)

<a id="rule-886c826cd67b5"></a> `ChunkKdaBwdWyDqkgFused._compute_grid`。tile 配置 `total_tiles` 取 `total_nt * HV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L468)

<a id="rule-e070e9ba7df6e"></a> `ChunkKdaBwdWyDqkgFused.kernel`。warp 数 `num_cuda_warps_total` 取 `len(self.cuda_warp_ids) + len(self.cuda2_warp_ids)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1188)

<a id="rule-6a31f48d48416"></a> `ChunkKdaBwdWyDqkgFused.kernel`。分支 `warp_idx in self.cuda_warp_ids or warp_idx in self.cuda2_warp_ids`。warp 配置 `warp_col_tile` 取 `warp_id // 2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1660)

<a id="rule-767a80d35fcdf"></a> `ChunkKdaBwdWyDqkgFused.kernel`。分支 `warp_idx in self.cuda_warp_ids or warp_idx in self.cuda2_warp_ids`。warp 配置 `warp_id` 取 `local_tidx // 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1658)

<a id="rule-c599ad6bd68db"></a> `ChunkKdaBwdWyDqkgFused.kernel`。分支 `warp_idx in self.cuda_warp_ids or warp_idx in self.cuda2_warp_ids`。warp 配置 `warp_row_tile` 取 `warp_id % 2`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1659)

<a id="rule-0547808eb2f60"></a> `ChunkKdaBwdWyDqkgFused.kernel`。分支 `非（warp_idx in self.cuda_warp_ids or warp_idx in self.cuda2_warp_ids）；非（warp_idx == self.load_warp_id）；warp_idx == self.mma_warp_id`。MMA 组织 `mma_vloop_phase` 取 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2425)

<a id="rule-8de0a2b7d54a9"></a> `CollectiveBuilder`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1459)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
