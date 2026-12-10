# PORTABLE · 内核配置如何取值（22）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e64ecce6b3762"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。MMA 组织 `NUM_MMA_Q_P` 取 `get_num_mma_q(CTA_TILE_Q_P)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L275)

<a id="rule-21a3fb830f4fb"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。warp 数 `NUM_WARPS_KV_D` 取 `get_num_warps_kv(CTA_TILE_Q_D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L237)

<a id="rule-6c3cd47f32c53"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。warp 数 `NUM_WARPS_KV_P` 取 `get_num_warps_kv(CTA_TILE_Q_P)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L274)

<a id="rule-64aa76e380829"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。warp 数 `NUM_WARPS_Q_D` 取 `get_num_warps_q(CTA_TILE_Q_D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L236)

<a id="rule-b04689ab07f27"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。warp 数 `NUM_WARPS_Q_P` 取 `get_num_warps_q(CTA_TILE_Q_P)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L273)

<a id="rule-081c88f3d68c2"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。线程布局 `max_smem_per_threadblock_p` 取 `max_smem_per_sm / num_ctas_per_sm_p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L285)

<a id="rule-dced5d85a8128"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_`。线程布局 `max_smem_per_threadblock` 取 `max_smem_per_sm / num_ctas_per_sm`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L259)

<a id="rule-add0dabcb37c0"></a> `::PODWithKVCacheTensorDispatched`。分支 `编译分支 FLASHINFER_POD_CUH_，条件分支 (KTraits_P::IsInvalid())，前项的 else 分支，条件分支 (KTraits_D::IsInvalid())，前项的 else 分支`。线程数 `num_threads_p` 取 `(NUM_WARPS_Q_P * NUM_WARPS_KV_P) * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L338)

<a id="rule-2ee18568a237d"></a> `::PlacementPtr`。共享内存配置 `SHARED_ELEMENTS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_raking_layout.cuh#L55)

<a id="rule-defc335650b8d"></a> `::PlacementPtr`。线程数 `MAX_RAKING_THREADS` 取 `::cuda::std::min(BlockThreads, detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_raking_layout.cuh#L58)

<a id="rule-d3308bfb9a214"></a> `::PlacementPtr`。线程数 `RAKING_THREADS` 取 `(SHARED_ELEMENTS + SEGMENT_LENGTH - 1) / SEGMENT_LENGTH`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_raking_layout.cuh#L65)

<a id="rule-d233e38808600"></a> `::QKRMSNorm`。分支 `编译分支 FLASHINFER_NORM_CUH_`。块配置 `needed_blocks` 取 `ceil_div(batch_size * num_heads, num_warps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L372)

<a id="rule-871c1c7d7faea"></a> `::QKRMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L277)

<a id="rule-3bd68776b710c"></a> `::RMSNormKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L42)

<a id="rule-62c370e31812a"></a> `::RMSNormQuantKernel`。分支 `编译分支 FLASHINFER_NORM_CUH_`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L155)

<a id="rule-a2c626a66cb70"></a> `::RadixTopKKernel_Unified`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。数量 `num_scalars` 取 `SINGLE_CTA ? 5 : 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1193)

<a id="rule-e7c4ee368601b"></a> `::RadixTopKMaskLogitsMultiCTA`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程数 `BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1524)

<a id="rule-18a1b9646cd6c"></a> `::RadixTopKMultiCTA`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程数 `BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2146)

<a id="rule-748fbee036a60"></a> `::RadixTopKPageTableTransformMultiCTA`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程数 `BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1939)

<a id="rule-641c8343bcc23"></a> `::RadixTopKRaggedTransformMultiCTA`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程数 `BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L2044)

<a id="rule-b80ec339b56fd"></a> `::RadixTopKRenormProbMultiCTA`。分支 `编译分支 FLASHINFER_TOPK_CUH_`。线程数 `BLOCK_THREADS` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1843)

<a id="rule-e7fd493b985e5"></a> `::S2G_warp_group_device_function`。流水模式 `STAGES_PER_PIPELINE` 取 `NUM_OF_STAGES / NUM_PIPELINES`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1283)

<a id="rule-67c916bd26dbf"></a> `::ScatterKeysGlobalAligned`。warp 配置 `ITEMS_PER_WARP` 取 `TILE_ITEMS / BLOCK_WARPS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L536)

<a id="rule-b8ceaa23a2d61"></a> `::SinglePrefillWithKVCacheDispatched`。MMA 组织 `NUM_MMA_D_QK` 取 `HEAD_DIM_QK / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2039)

<a id="rule-02c6306f67453"></a> `::SinglePrefillWithKVCacheDispatched`。MMA 组织 `NUM_MMA_D_VO` 取 `HEAD_DIM_VO / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2040)

<a id="rule-62e2425ca6a70"></a> `::SinglePrefillWithKVCacheDispatched`。MMA 组织 `NUM_MMA_Q` 取 `kBf16VOSplit ? 1 : get_num_mma_q(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2053)

<a id="rule-d20488e991114"></a> `::SinglePrefillWithKVCacheDispatched`。warp 数 `NUM_WARPS_KV` 取 `kBf16VOSplit ? 2 : get_num_warps_kv(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2052)

<a id="rule-7c9dbe910af6d"></a> `::SinglePrefillWithKVCacheDispatched`。warp 数 `NUM_WARPS_Q` 取 `kBf16VOSplit ? 2 : get_num_warps_q(CTA_TILE_Q)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2051)

<a id="rule-65be12963a574"></a> `::SinglePrefillWithKVCacheDispatched`。分支 `条件分支 (KTraits::IsInvalid())，前项的 else 分支`。线程数 `num_threads` 取 `(NUM_WARPS_Q * NUM_WARPS_KV) * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2132)

<a id="rule-ccb62cddb0fed"></a> `SM70_CuTe_Volta / CooperativeGemm7_TransformCustomOp_FMA`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L342)

<a id="rule-e6729d2c669a8"></a> `SM70_CuTe_Volta / CooperativeGemm7_TransformCustomOp_FMA`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L342)

<a id="rule-597577ac1adb1"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L223)

<a id="rule-bf063a2c84e84"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L250)

<a id="rule-fc7b36d698b7f"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L277)

<a id="rule-9ff4be7772c00"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L448)

<a id="rule-78ad1f7e87575"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L223)

<a id="rule-a164f112c343b"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L250)

<a id="rule-1e3e1b9eb4b35"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L277)

<a id="rule-0aa5f37f92608"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L448)

<a id="rule-5de71a255b569"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L296)

<a id="rule-8996344bd24de"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L323)

<a id="rule-6b57c8e3f5ee3"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L341)

<a id="rule-6ba97bb7edac2"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L368)

<a id="rule-94c160cee0405"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L296)

<a id="rule-1ff8ce6470386"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L323)

<a id="rule-2c24eb804d82d"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L341)

<a id="rule-fadaafc5c9a8c"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L368)

<a id="rule-2c37ad834ee2c"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L367)

<a id="rule-cdb1849e409f5"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L367)

<a id="rule-d7a01ac28401c"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L420)

<a id="rule-a207514dd3de6"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage10`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `10`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L420)

<a id="rule-29a6e4ec91290"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage11`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `11`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L457)

<a id="rule-d6c797b5f6c65"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage11`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `11`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L457)

<a id="rule-95d583a2bee5f"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L205)

<a id="rule-afd70a7db3917"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L232)

<a id="rule-18606939d3c35"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L259)

<a id="rule-24bd55d486d59"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L286)

<a id="rule-01649cf19f5eb"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L304)

<a id="rule-f71e234dcf232"></a> `SM90_Verify_PipelineAsync / Cluster1x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L322)

<a id="rule-fcc37fb0ed82f"></a> `SM90_Verify_PipelineAsync / Cluster2x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L340)

<a id="rule-fa77f24deaa0f"></a> `SM90_Verify_PipelineAsync / Cluster4x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L358)

<a id="rule-7144880a0fbcf"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L376)

<a id="rule-81f8727014e97"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L205)

<a id="rule-b8ce53e64db6a"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L232)

<a id="rule-9eece91d73652"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L259)

<a id="rule-f79dd2ba625a7"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L286)

<a id="rule-4cc1ff43e8c6b"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L304)

<a id="rule-e260379f70f47"></a> `SM90_Verify_PipelineAsync / Cluster1x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L322)

<a id="rule-cedc4d6df49d6"></a> `SM90_Verify_PipelineAsync / Cluster2x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L340)

<a id="rule-63f72374d8447"></a> `SM90_Verify_PipelineAsync / Cluster4x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L358)

<a id="rule-3cbf2d3167b28"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L376)

<a id="rule-f45720e733ff3"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L278)

<a id="rule-87d6268634d18"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L305)

<a id="rule-cd11e6f38c2ec"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L332)

<a id="rule-47614f571ad94"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L350)

<a id="rule-9133e259c3dcb"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L377)

<a id="rule-b7aaee2f738af"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L395)

<a id="rule-c504f5abf59a0"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L413)

<a id="rule-b5cc1423e32bb"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L431)

<a id="rule-1265f49021488"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L449)

<a id="rule-3c04dea44df01"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L278)

<a id="rule-dbe5ec477b04f"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L305)

<a id="rule-3e8c15a9a1914"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L332)

<a id="rule-63e82b3c4a3fb"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L350)

<a id="rule-0bb0846822611"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L377)

<a id="rule-eff598e7af903"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L395)

<a id="rule-7c623dd4a5471"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L413)

<a id="rule-85ac6d9837688"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L431)

<a id="rule-3aaea1274a8c0"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L449)

<a id="rule-a12b1b6217a0e"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L349)

<a id="rule-4d8115d33b95a"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L376)

<a id="rule-f6737c3e3ae5d"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L403)

<a id="rule-e745511b5370d"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L421)

<a id="rule-3e3e155345fb8"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L439)

<a id="rule-8f92710a4527e"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L457)

<a id="rule-d8b45fcfed9a0"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L475)

<a id="rule-1997ce2708d64"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x4_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L493)

<a id="rule-0cb2b47ea329a"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L511)

<a id="rule-a79dd2d301276"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L349)

<a id="rule-151cadc38de86"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage2`。分支 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L376)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
