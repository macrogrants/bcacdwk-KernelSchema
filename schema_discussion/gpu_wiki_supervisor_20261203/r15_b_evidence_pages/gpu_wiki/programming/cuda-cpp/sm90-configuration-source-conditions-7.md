# SM90 · 内核配置如何取值（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8f91a7687069d"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L532)

<a id="rule-1cada7558b24a"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L543)

<a id="rule-406296b438a75"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L542)

<a id="rule-24804e5b59d39"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L542)

<a id="rule-8e20f2d358500"></a> `::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L542)

<a id="rule-4df4a775e855f"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1007)

<a id="rule-6ed4fec70cc1b"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L976)

<a id="rule-55d9ef7a8cb92"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L947)

<a id="rule-8c5a0aadddb54"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L947)

<a id="rule-e4373a3c6bc28"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L853)

<a id="rule-cbf6db11b1275"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L853)

<a id="rule-8687b2ab4bdb5"></a> `::mma`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA_load)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L858)

<a id="rule-f4e5765c6653d"></a> `::mma`。缩放项 `ScaleMsPerWave` 取 `ScaleMsPerTile == 1 ? 1 : ScaleMsPerTile / NumSplitsM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L832)

<a id="rule-a283aa03efcd2"></a> `::mma`。缩放项 `ScaleMsPerWave` 取 `ScaleMsPerTile == 1 ? 1 : ScaleMsPerTile / NumSplitsM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L831)

<a id="rule-ece6633269a8b"></a> `::mma`。缩放项 `ScaleMsPerWave` 取 `ScaleMsPerTile == 1 ? 1 : ScaleMsPerTile / NumSplitsM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L831)

<a id="rule-127f4879d6e6e"></a> `::operator()`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L314)

<a id="rule-ffba26f36acbb"></a> `::operator()`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L315)

<a id="rule-1112879066068"></a> `::operator()`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L316)

<a id="rule-78f3a8ac2e1e9"></a> `::operator()`。MMA 组织 `K_PIPE_MMAS` 取 `DispatchPolicy::PipelineAsyncMmaStages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L315)

<a id="rule-2645bd504136d"></a> `::operator()`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L290)

<a id="rule-132001c1f105b"></a> `::operator()`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L291)

<a id="rule-4a4efce1f8a63"></a> `::operator()`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L292)

<a id="rule-6081089caa9d3"></a> `::operator()`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L291)

<a id="rule-9a7e846a9d363"></a> `::operator()`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L409)

<a id="rule-a0dc8b36f2286"></a> `::operator()`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L410)

<a id="rule-410f43d2368fd"></a> `::operator()`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L409)

<a id="rule-cc1f4c7659c85"></a> `::prefetch_MK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L676)

<a id="rule-401af01ec86b1"></a> `::prefetch_MK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L676)

<a id="rule-64b3abbf63ba7"></a> `::prefetch_MK`。分支 `条件分支 (lane_predicate)`。cluster 配置 `cluster_shape_x` 取 `get<0>(typename DispatchPolicy::ClusterShape())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L677)

<a id="rule-5813083f98ed6"></a> `::run_flash_splitkv_mla_kernel`。块配置 `num_m_block` 取 `cute::ceil_div(params.q_seq_per_hk, T::BLOCK_SIZE_M)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1339)

<a id="rule-cef23fae3336d"></a> `::select_tile16_wgn`。tile 配置 `kTargetTiles` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L46)

<a id="rule-cfc0dd848e91d"></a> `::select_tile16_wgn`。tile 配置 `kTileM` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L43)

<a id="rule-6cc238168f173"></a> `::select_tile16_wgn`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L44)

<a id="rule-1975da915d4af"></a> `::select_tile16_wgn`。tile 配置 `tiles_with_wgn2` 取 `ceil_div_int(m, kTileM) * ceil_div_int(n, kTileN * kWgn2) * split_k`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/entry.cc#L47)

<a id="rule-8cf3781c088f8"></a> `::sm90_bf16_bhd_hdr_bhr`。块配置 `load_block_m` 取 `config.storage_config.load_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L399)

<a id="rule-fb6c327f800af"></a> `::sm90_bf16_bhd_hdr_bhr`。块配置 `load_block_n` 取 `config.storage_config.load_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L404)

<a id="rule-65e898ada4ba6"></a> `::sm90_bf16_bhd_hdr_bhr`。块配置 `store_block_m` 取 `config.storage_config.store_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L409)

<a id="rule-074a5bb5820c3"></a> `::sm90_bf16_bhd_hdr_bhr`。块配置 `store_block_n` 取 `config.storage_config.store_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L410)

<a id="rule-0232d3d96a717"></a> `::sm90_bf16_bhr_hdr_bhd`。块配置 `load_block_m` 取 `config.storage_config.load_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L347)

<a id="rule-4f128875627cb"></a> `::sm90_bf16_bhr_hdr_bhd`。块配置 `load_block_n` 取 `config.storage_config.load_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L352)

<a id="rule-c8ba83b065c2a"></a> `::sm90_bf16_bhr_hdr_bhd`。块配置 `store_block_m` 取 `config.storage_config.store_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L357)

<a id="rule-8cfe12cb97f11"></a> `::sm90_bf16_bhr_hdr_bhd`。块配置 `store_block_n` 取 `config.storage_config.store_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bf16_gemm.hpp#L358)

<a id="rule-38a8a0da15594"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(__nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L74)

<a id="rule-e04aa4aa1036a"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(__nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L75)

<a id="rule-05a5bbbf426f3"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `BLOCK_K` 取 `BLOCK_K_ * kNumStagesPerMerge`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L56)

<a id="rule-e79bfef735906"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumMathRegisters` 取 `kNumMathThreads == 128 ? 248 : 224`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L129)

<a id="rule-dcdb43728b55d"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumTMARegisters` 取 `48`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L128)

<a id="rule-a1853d7f66415"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。尺寸 `WGMMA_A_SIZE_PER_STAGE` 取 `WGMMA::M * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L78)

<a id="rule-c9a7de798c82c"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumMinStages` 取 `5`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L54)

<a id="rule-b3fdb5763688e"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumStagesPerMerge` 取 `kDoMergeStages ? kNumStages_ / kNumMinStages : 1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L55)

<a id="rule-3a8c75d5eb70f"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumStages` 取 `kNumStages_ / kNumStagesPerMerge`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L57)

<a id="rule-5f14ff006d297"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。warp 配置 `WGMMA_M_PER_WARP` 取 `WGMMA::M / 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L282)

<a id="rule-32d65819ff604"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。块配置 `BLOCK_ATOM_K` 取 `BLOCK_K / kNumStagesPerMerge`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L216)

<a id="rule-45a529a9dbec2"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。块配置 `TMA_D_BLOCK_N` 取 `kSwizzleDMode == 0 ? BLOCK_N : (kSwizzleDMode / kNumElemBytes)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L281)

<a id="rule-3f06b19d8a3d8"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。块配置 `WAVE_BLOCK_M` 取 `BLOCK_M <= WGMMA::M ? BLOCK_M : WGMMA::M * 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L223)

<a id="rule-24268e8052ce4"></a> `::sm90_bf16_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。线程数 `kNumWGMMAStoreThreads` 取 `WAVE_BLOCK_M * (128 / WGMMA::M)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L229)

<a id="rule-e09de2074c2bc"></a> `::sm90_bmn_bnk_mn_gemm`。共享内存配置 `smem_a_per_stage` 取 `block_m * block_k * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L87)

<a id="rule-8811a954cf147"></a> `::sm90_bmn_bnk_mn_gemm`。共享内存配置 `smem_b_per_stage` 取 `block_n * block_k * sizeof(cutlass::bfloat16_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L88)

<a id="rule-1d83f8510886e"></a> `::sm90_bmn_bnk_mn_gemm`。块配置 `block_k` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L68)

<a id="rule-ae907d776d223"></a> `::sm90_bmn_bnk_mn_gemm`。块配置 `block_m` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L66)

<a id="rule-b41a928573cfe"></a> `::sm90_bmn_bnk_mn_gemm`。块配置 `block_n` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L67)

<a id="rule-e1ae3b4b90536"></a> `::sm90_bmn_bnk_mn_gemm`。块配置 `num_mn_blocks` 取 `ceil_div(m, block_m) * ceil_div(n, block_n)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L80)

<a id="rule-dae156ce0fe1e"></a> `::sm90_bmn_bnk_mn_gemm`。块配置 `num_sk_blocks` 取 `s * (k / block_k)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L81)

<a id="rule-8e1b84de89759"></a> `::sm90_bmn_bnk_mn_gemm`。屏障 `smem_barrier` 取 `num_stages * 8 * 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L89)

<a id="rule-5fa828dc5a3a2"></a> `::sm90_bmn_bnk_mn_gemm`。线程数 `num_math_threads` 取 `256`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L70)

<a id="rule-85cd56ed295f6"></a> `::sm90_bmn_bnk_mn_gemm`。线程数 `num_tma_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp#L69)

<a id="rule-8141950b39778"></a> `::sm90_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(__nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L37)

<a id="rule-c15e89005b33f"></a> `::sm90_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(__nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L38)

<a id="rule-fbb38a89da689"></a> `::sm90_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumMathRegisters` 取 `232`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L86)

<a id="rule-2ca54d02bdc0b"></a> `::sm90_bmn_bnk_mn_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumTMARegisters` 取 `40`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L85)

<a id="rule-8a4de279f45ed"></a> `::sm90_dispatch_gemm_to_cutlass`。tile 配置 `Ktile` 取 `128 / sizeof(ActivationType)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template_sm90.h#L204)

<a id="rule-601d02bf3185c"></a> `::sm90_dispatch_mainloop_schedules`。几何形状 `tile_shapes_supported` 取 `are_tile_shapes_supported<CTAShape, ClusterShape>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template_sm90.h#L111)

<a id="rule-f4f644f4b87ee"></a> `::sm90_fp8_bmm`。块配置 `load_block_m` 取 `config.storage_config.load_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d2d.hpp#L317)

<a id="rule-0f5950d4bd622"></a> `::sm90_fp8_bmm`。块配置 `load_block_n` 取 `config.storage_config.load_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d2d.hpp#L324)

<a id="rule-d2ac7186fa8bd"></a> `::sm90_fp8_bmm`。块配置 `store_block_m` 取 `config.storage_config.store_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d2d.hpp#L331)

<a id="rule-0408933b58155"></a> `::sm90_fp8_bmm`。块配置 `store_block_n` 取 `config.storage_config.store_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d2d.hpp#L332)

<a id="rule-448509d3c0a26"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `ALIGNED_SMEM_SFB_SIZE_PER_STAGE` 取 `math::constexpr_align(SMEM_SFB_SIZE_PER_STAGE, 128u)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L75)

<a id="rule-6e46250593d89"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L71)

<a id="rule-a4765c3503426"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L72)

<a id="rule-d3ba66167fb42"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_SFA_SIZE_PER_STAGE` 取 `BLOCK_M * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L73)

<a id="rule-5ff089fdf740a"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_SFB_SIZE_PER_STAGE` 取 `BLOCK_N * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L74)

<a id="rule-776f4c59ebd04"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_TENSOR_MAP_SIZE` 取 `(kGemmType == GemmType::KGroupedContiguous ? sizeof(cute::TmaDescriptor) * 2 : 0)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L69)

<a id="rule-13d3d97aa57ce"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumMathRegisters` 取 `(kNumPipelineUnrolls == 0 ? 232 : 240)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L155)

<a id="rule-5016f174e6fcd"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumTMARegisters` 取 `(kNumPipelineUnrolls == 0 ? 40 : 24)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L154)

<a id="rule-7239319f2f040"></a> `::sm90_fp8_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。屏障 `SMEM_BARRIER_OFFSET` 取 `SMEM_SF_OFFSET + kNumStages * (SMEM_SFA_SIZE_PER_STAGE + ALIGNED_SMEM_SFB_SIZE_PER_STAGE)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh#L119)

<a id="rule-6ede2a39c0f8a"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `ALIGNED_SMEM_SFA_SIZE_PER_STAGE` 取 `math::constexpr_align(SMEM_SFA_SIZE_PER_STAGE, 128u)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L82)

<a id="rule-639144cbe5e8b"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L79)

<a id="rule-7d86d8b044346"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L80)

<a id="rule-cc783ad472628"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_SFA_SIZE_PER_STAGE` 取 `BLOCK_M * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L81)

<a id="rule-d0a20da5f447a"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumMathRegisters` 取 `kNumMathThreads == 128 ? 248 : 232`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L148)

<a id="rule-24a9b9dbaf34b"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumTMARegisters` 取 `40`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L147)

<a id="rule-5f55f92588ac4"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。尺寸 `WGMMA_A_SIZE_PER_STAGE` 取 `WGMMA::M * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L88)

<a id="rule-f89b9d9b99b3b"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。缩放项 `kMustUseUniformedScaleB` 取 `(BLOCK_K % BLOCK_N == 0)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L77)

<a id="rule-9d2839ba960a6"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。warp 配置 `WGMMA_M_PER_WARP` 取 `WGMMA::M / 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L362)

<a id="rule-c6b49b72ea4f3"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。块配置 `TMA_D_BLOCK_N` 取 `kSwizzleDMode == 0 ? BLOCK_N : (kSwizzleDMode / kNumElemBytes)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L361)

<a id="rule-25bb65e27e42a"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。块配置 `WAVE_BLOCK_M` 取 `BLOCK_M <= WGMMA::M ? BLOCK_M : WGMMA::M * 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L254)

<a id="rule-2f437530456f2"></a> `::sm90_fp8_gemm_1d2d_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx >= kNumMathThreads / 32)，前项的 else 分支`。线程数 `kNumWGMMAStoreThreads` 取 `WAVE_BLOCK_M * (128 / WGMMA::M)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L260)

<a id="rule-8665fbab169d1"></a> `::sm90_fp8_mqa_logits`。共享内存配置 `SMEM_KV_SIZE_PER_STAGE` 取 `BLOCK_KV * kHeadDim * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L63)

<a id="rule-d503b1e7a14c1"></a> `::sm90_fp8_mqa_logits`。共享内存配置 `SMEM_Q_SIZE_PER_STAGE` 取 `BLOCK_Q * kNumHeads * kHeadDim * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L61)

<a id="rule-3c6aaa313d14b"></a> `::sm90_fp8_mqa_logits`。共享内存配置 `SMEM_WEIGHT_SIZE_PER_STAGE` 取 `BLOCK_Q * kNumHeads * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh#L62)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
