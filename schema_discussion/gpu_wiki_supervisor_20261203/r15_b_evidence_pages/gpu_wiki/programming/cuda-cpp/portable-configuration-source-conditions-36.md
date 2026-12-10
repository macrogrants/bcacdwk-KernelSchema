# PORTABLE · 内核配置如何取值（36）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-56c5c9e243367"></a> `::role_update_state_horizontal`。线程布局 `elemsPerThreadEpilogue` 取 `DIM / warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L219)

<a id="rule-59cca1f2b993b"></a> `::role_update_state_horizontal`。线程布局 `sramReadsPerThreadPerTile` 取 `numBanks / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L182)

<a id="rule-8f2cb9f3597a8"></a> `::role_update_state_horizontal`。线程布局 `stateValuesPerThread` 取 `DSTATE_PAD / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L173)

<a id="rule-707102cd9595b"></a> `::role_update_state_horizontal`。线程数 `numComputeThreads` 取 `horiz::NUM_COMPUTE_WARPS_PER_GROUP * warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L234)

<a id="rule-2fbadc5996a63"></a> `::rope_norm_store_kv_fp8_kernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L361)

<a id="rule-feff361ba267e"></a> `::rope_norm_store_kv_fp8_kernel`。线程布局 `kItemPerThread` 取 `16 / sizeof(DType)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L617)

<a id="rule-6672d8e2c406f"></a> `::rope_norm_store_kv_fp8_kernel`。线程布局 `kItemPerThread` 取 `16 / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L467)

<a id="rule-43221e6a64d26"></a> `::rope_norm_store_kv_fp8_kernel`。线程布局 `kNumItemPerThread` 取 `kNumRoundsHalf * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L365)

<a id="rule-411ed3291b5c3"></a> `::rope_norm_store_kv_fp8_kernel`。分支 `条件分支 (bid >= num_compute_blocks)，条件分支 (zero_from < zero_to)`。线程布局 `kKItemPerThread` 取 `16 / sizeof(QType)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L400)

<a id="rule-83b470f19a6ab"></a> `::rope_norm_store_kv_fp8_kernel`。分支 `条件分支 (kNormPolicy > 0)`。线程布局 `kItemPerThread` 取 `16 / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L445)

<a id="rule-542194aeb543a"></a> `::rope_norm_store_kv_kernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L91)

<a id="rule-e04e23b83ec9e"></a> `::rope_norm_store_kv_kernel`。线程布局 `kItemPerThread` 取 `16 / sizeof(DType)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L326)

<a id="rule-bb2100da7f119"></a> `::rope_norm_store_kv_kernel`。线程布局 `kItemPerThread` 取 `16 / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L200)

<a id="rule-3e1f8559e7ec9"></a> `::rope_norm_store_kv_kernel`。线程布局 `kNumItemPerThread` 取 `kNumRoundsHalf * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L95)

<a id="rule-e5a2f46d60a51"></a> `::rope_norm_store_kv_kernel`。分支 `条件分支 (bid >= num_compute_blocks)，条件分支 (zero_from < zero_to)`。线程布局 `kKItemPerThread` 取 `16 / sizeof(DType)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L131)

<a id="rule-87dbdb0095b5c"></a> `::rope_norm_store_kv_kernel`。分支 `条件分支 (kNormPolicy > 0)`。线程布局 `kItemPerThread` 取 `16 / sizeof(float)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L178)

<a id="rule-8df4739e2497d"></a> `::router_gemm_kernel`。warp 数 `kNumWarps` 取 `kBlockSize / kWarpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L50)

<a id="rule-45a1b7da01e86"></a> `::router_gemm_kernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/dsv3_router_gemm.cuh#L49)

<a id="rule-7d1c99fa254e6"></a> `::routingIndicesBlockKernel`。线程布局 `ExpertsPerThread` 取 `MaxNumExperts / NumThreadsBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L59)

<a id="rule-883de66f67d68"></a> `::routingIndicesBlockKernel`。线程数 `NumThreadsBlock` 取 `MaxNumExperts <= 1024 ? MaxNumExperts : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L58)

<a id="rule-558425cefd011"></a> `::routingIndicesCoopKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。步幅 `IterStride` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L999)

<a id="rule-7140a6456fa98"></a> `::routingIndicesCoopKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。线程布局 `MaxExpandedIdxPerThread` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L972)

<a id="rule-6f834ef56180a"></a> `::routingIndicesCoopKernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。线程数 `NumThreads` 取 `MaxNumExperts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L963)

<a id="rule-d8d0461ad406e"></a> `::routingIndicesDynBlockKernel`。warp 数 `NumExpertWarps` 取 `NumThreadsExperts / WarpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L382)

<a id="rule-af105de282b2f"></a> `::routingIndicesDynBlockKernel`。线程布局 `ExpertsPerThread` 取 `MaxNumExperts / NumThreadsExperts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L381)

<a id="rule-45cb1d963e392"></a> `::routingIndicesDynBlockKernel`。线程数 `NumThreadsExperts` 取 `MaxNumExperts <= 1024 ? MaxNumExperts : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_custom.cu#L380)

<a id="rule-b5e73a6f0a466"></a> `::routingIndicesHistogramKernel`。线程布局 `ExpertsPerThread` 取 `MaxNumExperts / NumThreadsBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L543)

<a id="rule-644e8f0e30f1d"></a> `::routingIndicesHistogramKernel`。线程布局 `NumEltsPerThread` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L551)

<a id="rule-42ce65b1ae141"></a> `::routingIndicesHistogramKernel`。线程数 `NumThreadsBlock` 取 `MaxNumExperts <= 1024 ? MaxNumExperts : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L542)

<a id="rule-ff3bd70903b41"></a> `::routingIndicesOffsetsKernel`。块配置 `MaxExpandedIdxPerBlock` 取 `NumThreadsBlock * MaxExpandedIdxPerThread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L658)

<a id="rule-ad6a7492cb7e0"></a> `::routingIndicesOffsetsKernel`。线程布局 `ExpertsPerThread` 取 `MaxNumExperts / NumThreadsBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L645)

<a id="rule-4860a1ed63b32"></a> `::routingIndicesOffsetsKernel`。线程布局 `MaxExpandedIdxPerThread` 取 `NumEltsPerOffsetTilePerThread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L656)

<a id="rule-35087c74c308c"></a> `::routingIndicesOffsetsKernel`。线程数 `NumThreadsBlock` 取 `MaxNumExperts <= 1024 ? MaxNumExperts : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L644)

<a id="rule-1452725e4a605"></a> `::routingIndicesOffsetsKernel`。分支 `条件分支 (tileIdx < numTiles - 1)，前项的 else 分支`。步幅 `IterStride` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L807)

<a id="rule-9141c58d6dcc5"></a> `::routingIndicesWarpKernel`。线程布局 `ExpertsPerThread` 取 `sizeof(int32_t)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_llama4.cu#L81)

<a id="rule-bc7d6a254b236"></a> `::routingMainKernel`。分支 `条件分支 (params.mPtrScores != nullptr)，条件分支 (KernelParams::UseGroups)，前项的 else 分支，条件分支 (KernelParams::MaxNumExperts > topk::MaxNumExpertsUnit)，条件分支 (warpIdx == 0)`。线程布局 `NumInterTopKPerThread` 取 `(NumInterTopK - 1) / WarpSize + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_deepseek.cu#L289)

<a id="rule-89b6c0350a930"></a> `::routingPermutation`。cluster 配置 `MaxNumTokensSingleCluster` 取 `NumBlocksPerCluster * NumThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L277)

<a id="rule-636d23db0ab16"></a> `::routingPermutation`。步幅 `IterStride` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L342)

<a id="rule-8e2f04bea81d5"></a> `::routingPermutation`。线程数 `NumThreadsPerCluster` 取 `NumThreads * NumBlocksPerCluster`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingKernel.cuh#L279)

<a id="rule-c71631d3b4b37"></a> `::run`。分支 `条件分支 (GemmKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。cluster 配置 `kClusterLaunch` 取 `GemmKernel::ArchTag::kMinComputeCapability == 90`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L447)

<a id="rule-19286487d9af1"></a> `::run`。分支 `条件分支 (GemmKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。cluster 配置 `kClusterLaunch` 取 `GemmKernel::ArchTag::kMinComputeCapability == 90`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L445)

<a id="rule-2ed13ba3461f8"></a> `::run`。分支 `条件分支 (GemmKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。cluster 配置 `kClusterLaunch` 取 `GemmKernel::ArchTag::kMinComputeCapability == 90`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L459)

<a id="rule-b5c4c5a1d8c4b"></a> `::run`。分支 `条件分支 (GemmKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。cluster 配置 `kClusterLaunch` 取 `GemmKernel::ArchTag::kMinComputeCapability == 90`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L459)

<a id="rule-a79bb39116937"></a> `::runGemm`。线程数 `kNumMathThreadsPerGroup` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L195)

<a id="rule-61b5601ad9bca"></a> `::runGemm`。线程数 `kNumMathThreadsPerGroup` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L291)

<a id="rule-cc5e21beca371"></a> `::runGemm`。线程数 `kNumMathThreadsPerGroup` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L384)

<a id="rule-5185803c3abeb"></a> `::runGemm`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L194)

<a id="rule-fcfd4fb212f08"></a> `::runGemm`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L290)

<a id="rule-0cb30b845394f"></a> `::runGemm`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L383)

<a id="rule-11dea0ee5714a"></a> `::runGemmSwapAB`。线程数 `kNumMathThreadsPerGroup` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L246)

<a id="rule-9147d9f5362d2"></a> `::runGemmSwapAB`。线程数 `kNumMathThreadsPerGroup` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L339)

<a id="rule-79ea9ca6db742"></a> `::runGemmSwapAB`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L245)

<a id="rule-a73c0673b3ace"></a> `::runGemmSwapAB`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L338)

<a id="rule-db04e7005fd07"></a> `::run_flash_bwd_seqk_parallel`。块配置 `num_m_block` 取 `(params.seqlen_q + Kernel_traits::kBlockM - 1) / Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L74)

<a id="rule-ab383f602c2de"></a> `::run_flash_bwd_seqk_parallel`。块配置 `num_n_block` 取 `(params.seqlen_k + Kernel_traits::kBlockN - 1) / Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L76)

<a id="rule-5674057f23540"></a> `::run_flash_fwd`。块配置 `num_m_block` 取 `(params.seqlen_q + Kernel_traits::kBlockM - 1) / Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L63)

<a id="rule-99ab8d3d712fe"></a> `::run_flash_fwd`。块配置 `num_m_block` 取 `(params.seqlen_q + Kernel_traits::kBlockM - 1) / Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L63)

<a id="rule-1a1742f55b4e7"></a> `::run_flash_mla_combine_kernel`。块配置 `BLOCK_SIZE_M` 取 `8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L193)

<a id="rule-a908251b4c98c"></a> `::run_flash_mla_combine_kernel`。线程数 `NUM_THREADS` 取 `BLOCK_SIZE_M*32`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L194)

<a id="rule-eed4e3a0bde5e"></a> `::run_flash_splitkv_fwd`。块配置 `num_m_block` 取 `(params.seqlen_q + Kernel_traits::kBlockM - 1) / Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L106)

<a id="rule-106a229b4b825"></a> `::run_flash_splitkv_fwd`。块配置 `num_m_block` 取 `(params.seqlen_q + Kernel_traits::kBlockM - 1) / Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L106)

<a id="rule-cb9b84c7592a8"></a> `::run_routine`。块配置 `K_BLOCK_MAX` 取 `cute::size<2>(tOrInput)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L269)

<a id="rule-e79a6d4574aea"></a> `::run_routine`。块配置 `K_BLOCK_MAX` 取 `cute::size<2>(tOrInput)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L640)

<a id="rule-af0f1e4a1780a"></a> `::scan_impl`。线程数 `num_threads` 取 `omp_get_max_threads()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/scan.h#L75)

<a id="rule-219ce951e115e"></a> `::scatter_kernel`。warp 配置 `warp_id` 取 `tid / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L68)

<a id="rule-15dbb8f688c18"></a> `::scatter_kernel`。尺寸 `tile_size` 取 `ITEMS_PER_THREAD * LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L62)

<a id="rule-20d0d4b3e84f5"></a> `::scatter_load_A_tile`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L26)

<a id="rule-3905ec5d86cac"></a> `::scatter_load_A_tile`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L25)

<a id="rule-3ed8475280b77"></a> `::scatter_load_A_tile`。线程布局 `k_thread` 取 `threadIdx.x % kThreadsPerRow`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L34)

<a id="rule-a22a4010441a0"></a> `::scatter_load_A_tile`。线程数 `kThreadsPerRow` 取 `kTileK / kElemsPerAtom`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L28)

<a id="rule-1fa9ba4914521"></a> `::selective_state_update_kernel_producer_consumer_horizontal`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。warp 数 `numWarps` 取 `1 + consumerWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1050)

<a id="rule-40b3990541ebc"></a> `::selective_state_update_kernel_producer_consumer_horizontal`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90，条件分支 (warp == consumerWarps)，前项的 else 分支`。warp 配置 `rowsPerWarp` 取 `warpSize / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1147)

<a id="rule-d509d8f1e23e8"></a> `::selective_state_update_kernel_producer_consumer_vertical`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L639)

<a id="rule-a3b130417722d"></a> `::selective_state_update_kernel_producer_consumer_vertical`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。warp 数 `numWarps` 取 `1 + consumerWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L662)

<a id="rule-55674c87a9ea4"></a> `::selective_state_update_kernel_simple`。warp 配置 `rowsPerWarp` 取 `(ROWS_PER_BLOCK + numWarps - 1) / numWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L107)

<a id="rule-155ea7de83232"></a> `::selective_state_update_kernel_simple`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L81)

<a id="rule-78a9420aae00f"></a> `::selective_state_update_kernel_simple_mtp`。流水级数 `STATE_STAGES` 取 `(numPasses == 1) ? 1 : 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L583)

<a id="rule-fef600e90395e"></a> `::set_params_splitkv`。块配置 `block_n` 取 `head_size <= 64 ? 256 : (head_size <= 128 ? 128 : 64)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L305)

<a id="rule-6c893761a591c"></a> `::set_params_splitkv`。块配置 `block_n` 取 `head_size <= 64 ? 256 : (head_size <= 128 ? 128 : 64)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L305)

<a id="rule-2a0681a3f180c"></a> `::set_params_splitkv`。块配置 `num_m_blocks` 取 `(max_seqlen_q + 64 - 1) / 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L309)

<a id="rule-677a5ee47d140"></a> `::set_params_splitkv`。块配置 `num_m_blocks` 取 `(max_seqlen_q + 64 - 1) / 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L309)

<a id="rule-ef2072920245f"></a> `::set_params_splitkv`。块配置 `num_n_blocks` 取 `(max_seqlen_k + block_n - 1) / block_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L306)

<a id="rule-3f0e974555051"></a> `::set_params_splitkv`。块配置 `num_n_blocks` 取 `(max_seqlen_k + block_n - 1) / block_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L306)

<a id="rule-b3f0640bd05e3"></a> `::setup_decode`。数量 `NUM_DECODE_KERNELS` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L470)

<a id="rule-39adeead0f782"></a> `::sgemv_k16`。warp 大小 `K_WARP_SIZE` 取 `(WARP_SIZE + ROW_PER_WARP - 1) / ROW_PER_WARP`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L896)

<a id="rule-037014d10d1a1"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_K` 取 `size<2>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L300)

<a id="rule-6d68d9742a6d0"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_K` 取 `size<2>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L300)

<a id="rule-e470f51d7280c"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_K` 取 `size<2>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L300)

<a id="rule-02a68599ed1fa"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_K` 取 `size<2>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L300)

<a id="rule-a24b770571395"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_M` 取 `Is2sm ? size<0>(TileShape_MNK{}) / 2 : size<0>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L298)

<a id="rule-24f08fdb5435d"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_M` 取 `Is2sm ? size<0>(TileShape_MNK{}) / 2 : size<0>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L298)

<a id="rule-f77d0fc7928c2"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_M` 取 `Is2sm ? size<0>(TileShape_MNK{}) / 2 : size<0>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L298)

<a id="rule-b6d9b8b0b5389"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_M` 取 `Is2sm ? size<0>(TileShape_MNK{}) / 2 : size<0>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L298)

<a id="rule-508f9d15afd6c"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_N` 取 `size<1>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L299)

<a id="rule-969f54a484c20"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_N` 取 `size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L299)

<a id="rule-a353adc2b2fc8"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_N` 取 `size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L299)

<a id="rule-3519401d799e7"></a> `::sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement`。几何形状 `TileShape_N` 取 `size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L299)

<a id="rule-a761be7815893"></a> `::sm90_dispatch_moe_mixed_dtype_gemm_to_cutlass`。分支 `编译分支 defined(ENABLE_FP4)`。tile 配置 `Ntile` 取 `(std::is_same_v<WeightType, __nv_fp4_e2m1>) ? 64 : 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L165)

<a id="rule-59a72e7cae171"></a> `::sm90_dispatch_moe_mixed_dtype_gemm_to_cutlass`。分支 `编译分支 defined(ENABLE_FP4)，前项的 else 分支`。tile 配置 `Ktile` 取 `128 * PackedScalesNum / sizeof(T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L171)

<a id="rule-f84c47ae041a0"></a> `::sm90_dispatch_moe_mixed_dtype_gemm_to_cutlass`。分支 `编译分支 defined(ENABLE_FP4)，前项的 else 分支`。tile 配置 `Ntile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L170)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
