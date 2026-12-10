# SM90 · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b878b075b7724"></a> `::copy_vec_pred`。线程数 `ThreadShapeRows` 取 `shape<0>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L571)

<a id="rule-450d4a5a3c6d0"></a> `::copy_vec_pred`。线程数 `ThreadShapeRows` 取 `shape<0>(ThreadShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L570)

<a id="rule-4d81c365c46b2"></a> `::cute::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (kMajorMode == cute::UMMA::Major::K)，前项的 else 分支`。块配置 `BLOCK_MN_ATOM` 取 `get_inner_block_atom_size<BLOCK_MN, kSwizzleMode, dtype_t>()`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/mma/sm90.cuh#L261)

<a id="rule-5a9874ff128aa"></a> `::cute::tuple<bool, uint32_t> spread_arrivals_to_warp`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L91)

<a id="rule-f3cb20b5079f6"></a> `::cute::tuple<bool, uint32_t> spread_arrivals_to_warp`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L91)

<a id="rule-4a8abdeb1ed5a"></a> `::cute::tuple<bool, uint32_t> spread_arrivals_to_warp`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L91)

<a id="rule-185223f031a3c"></a> `::cute::tuple<bool, uint32_t> spread_arrivals_to_warpgroup`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L102)

<a id="rule-50b670d3f1922"></a> `::cute::tuple<bool, uint32_t> spread_arrivals_to_warpgroup`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L102)

<a id="rule-c379da551fe96"></a> `::cute::tuple<bool, uint32_t> spread_arrivals_to_warpgroup`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L102)

<a id="rule-d7ab71893e7c4"></a> `::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L415)

<a id="rule-d8f9ab15b218f"></a> `::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L414)

<a id="rule-3f03eca8773c5"></a> `::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L399)

<a id="rule-598929d0d4436"></a> `::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L412)

<a id="rule-50a0fc40a2f1a"></a> `::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L414)

<a id="rule-a2322255190ac"></a> `::fixup`。屏障 `MaxNumNamedBarriers` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L415)

<a id="rule-db8451aab6429"></a> `::flash_fwd_splitkv_mla_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L976)

<a id="rule-84f0a1c1f8fdd"></a> `::flash_fwd_splitkv_mla_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `warpgroup_idx` 取 `threadIdx.x / 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L975)

<a id="rule-9a5ddc4f98c04"></a> `::flash_fwd_splitkv_mla_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。块配置 `kBlockN` 取 `T::PAGE_BLOCK_SIZE`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1028)

<a id="rule-a1180d2948346"></a> `::flash_fwd_splitkv_mla_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。块配置 `m_block_idx` 取 `blockIdx.x`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L972)

<a id="rule-c0a4dcafaed31"></a> `::flash_fwd_splitkv_mla_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。块配置 `start_block_idx` 取 `batch_idx == sched_meta.begin_req_idx ? sched_meta.begin_block_idx : 0`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1031)

<a id="rule-94b8d74b456bd"></a> `::gemm_bf16xfp32_entry`。分支 `条件分支 (cfg.split_k != 1)，条件分支 (split_flag.has_value())，前项的 else 分支`。tile 配置 `tile_m` 取 `cfg.kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L118)

<a id="rule-30803270dfb59"></a> `::gemm_bf16xfp32_entry`。分支 `条件分支 (cfg.split_k != 1)，条件分支 (split_flag.has_value())，前项的 else 分支`。tile 配置 `tile_n` 取 `64 * cfg.k_warpgroup_n`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L119)

<a id="rule-58f915878e7cf"></a> `::get_grid_shape`。MMA 组织 `GemmMAlignedMax` 取 `cutlass::round_up(GemmM, MaxAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L189)

<a id="rule-a74ae50dafba8"></a> `::get_grid_shape`。MMA 组织 `GemmMAlignedMax` 取 `cutlass::round_up(GemmM, MaxAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L189)

<a id="rule-e424e70ef4b2f"></a> `::get_grid_shape`。MMA 组织 `GemmMAlignedMax` 取 `cutlass::round_up(GemmM, MaxAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L188)

<a id="rule-015b9b1fd0fc1"></a> `::get_grid_shape`。MMA 组织 `GemmMAlignedMax` 取 `cutlass::round_up(GemmM, MaxAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L189)

<a id="rule-21b8f55ebc588"></a> `::get_grid_shape`。MMA 组织 `GemmMAlignedMax` 取 `cutlass::round_up(GemmM, MaxAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L189)

<a id="rule-8fc4e9f3cce75"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentK` 取 `cutlass::const_max(TensorEAlignmentK, TensorAAlignmentK)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L186)

<a id="rule-0be7877a25250"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentK` 取 `cutlass::const_max(TensorEAlignmentK, TensorAAlignmentK)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L186)

<a id="rule-78e515c2bd590"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentK` 取 `cutlass::const_max(TensorEAlignmentK, TensorAAlignmentK)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L185)

<a id="rule-34911f02fc9a6"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentK` 取 `cutlass::const_max(TensorEAlignmentK, TensorAAlignmentK)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L186)

<a id="rule-f4e340180ed66"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentK` 取 `cutlass::const_max(TensorEAlignmentK, TensorAAlignmentK)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L186)

<a id="rule-7dfad7ab4822d"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentM` 取 `cutlass::const_max(TensorEAlignmentM, TensorAAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L185)

<a id="rule-dea7257766346"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentM` 取 `cutlass::const_max(TensorEAlignmentM, TensorAAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L185)

<a id="rule-5a8b1e6e9fe4c"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentM` 取 `cutlass::const_max(TensorEAlignmentM, TensorAAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L184)

<a id="rule-ba08b3cddca98"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentM` 取 `cutlass::const_max(TensorEAlignmentM, TensorAAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L185)

<a id="rule-939bdabc7cef3"></a> `::get_grid_shape`。对齐要求 `MaxAlignmentM` 取 `cutlass::const_max(TensorEAlignmentM, TensorAAlignmentM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L185)

<a id="rule-d54c0ca46124b"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L328)

<a id="rule-00289ae16681f"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L340)

<a id="rule-fc16e9e44064d"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L297)

<a id="rule-c6cd95565ef43"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L240)

<a id="rule-a5567a07ec4be"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L346)

<a id="rule-38e9e4d72314b"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L346)

<a id="rule-db9cf6a739d09"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L328)

<a id="rule-3728def5461ad"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L328)

<a id="rule-976a6a805a0fc"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L327)

<a id="rule-8a074b9bc6d46"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L340)

<a id="rule-f9baf68647eb8"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L358)

<a id="rule-55a8074acb583"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L358)

<a id="rule-2fdd556aaaf98"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L340)

<a id="rule-0a28222bb114c"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L339)

<a id="rule-154b5fa78d2b4"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L297)

<a id="rule-ce05092879204"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L299)

<a id="rule-233f4b9e00c65"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L299)

<a id="rule-1e5c8ec2fa40d"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L265)

<a id="rule-2819a4a402602"></a> `::get_workspace_size`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L283)

<a id="rule-1532f99975c0d"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L379)

<a id="rule-f0dc39038aa8f"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L282)

<a id="rule-ef9b13884e253"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L534)

<a id="rule-217b8fcb59f0a"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L378)

<a id="rule-0713977d6dd9b"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L379)

<a id="rule-bcc22fa3e9211"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L379)

<a id="rule-46bde0c2eb9c2"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L532)

<a id="rule-58f51e1e82fe9"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L532)

<a id="rule-7477b2cdeb477"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L282)

<a id="rule-ac3f5885b0139"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L282)

<a id="rule-c3dc3b7690dec"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L280)

<a id="rule-0f64e71f76cfa"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L280)

<a id="rule-55725a2677ffb"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L280)

<a id="rule-ebc11c6fdf460"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L360)

<a id="rule-1178af2dd6f00"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L359)

<a id="rule-281a5fccf9ad6"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L357)

<a id="rule-19bf79d568f39"></a> `::get_workspace_size`。尺寸 `SizeOfCuTensorMap` 取 `sizeof(cute::TmaDescriptor)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L359)

<a id="rule-ec8e7cdbf79ae"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `(is_destination_supported ? NumEpilogueWarpGroups : 0) + (is_source_supported ? 1 : 0)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L376)

<a id="rule-5d0dcebef5eda"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L281)

<a id="rule-727fab90584f0"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L281)

<a id="rule-8ce3e62f55f18"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L281)

<a id="rule-950328ea328fb"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L279)

<a id="rule-98cbff0c75a9b"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L279)

<a id="rule-5fae2102a62a2"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L279)

<a id="rule-61f0732e9beb2"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L359)

<a id="rule-53537849f938f"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L358)

<a id="rule-6a6c4c80e5b74"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L356)

<a id="rule-83655bfb8bc98"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L358)

<a id="rule-6803598b5a39f"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `NumEpilogueWarpGroups + (cute::is_void_v<ElementC> ? 0 : 1)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L377)

<a id="rule-4254e1fd6e588"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `NumEpilogueWarpGroups + (cute::is_void_v<ElementC> ? 0 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L377)

<a id="rule-18d8132d1fccb"></a> `::get_workspace_size`。数量 `NumInputTensors` 取 `NumEpilogueWarpGroups + (cute::is_void_v<ElementC> ? 0 : 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L377)

<a id="rule-2d82766a67815"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L313)

<a id="rule-785df244e417a"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L239)

<a id="rule-936526728a51e"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L312)

<a id="rule-8cef613f8765b"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L314)

<a id="rule-baf11329adc49"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L315)

<a id="rule-28c85aae7d0b7"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L291)

<a id="rule-b41f2f07d2901"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L315)

<a id="rule-3227f7c389ea4"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L239)

<a id="rule-43aaeb4f6afb5"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L238)

<a id="rule-3e8f0f76118ba"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L241)

<a id="rule-b26fdb8dc0096"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L241)

<a id="rule-26fec272e4b06"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L357)

<a id="rule-a7c902313fe47"></a> `::initialize_workspace`。tile 配置 `NumEpilogueSubTiles` 取 `CollectiveEpilogue::get_store_pipe_increment(TileShape{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L369)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
