# PORTABLE · 内核配置如何取值（26）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d1deff86d4105"></a> `::attention_with_kvcache_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3442)

<a id="rule-dac6790cb7334"></a> `::attention_with_kvcache_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3444)

<a id="rule-88ef0f9b95c3d"></a> `::attention_with_kvcache_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kBlockSize` 取 `Config::kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3446)

<a id="rule-c7b72bc49edae"></a> `::attention_with_kvcache_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kNumBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3567)

<a id="rule-88a719337f790"></a> `::attention_with_kvcache_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L594)

<a id="rule-c5de00b0287c9"></a> `::attention_with_kvcache_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L592)

<a id="rule-83ccad2aa4319"></a> `::attention_with_kvcache_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L593)

<a id="rule-04827b60f8ebb"></a> `::attention_with_kvcache_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L595)

<a id="rule-6b7cb4cf76003"></a> `::attention_with_kvcache_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kBlockSize` 取 `Config::kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L597)

<a id="rule-f03f8668e9af5"></a> `::attention_with_kvcache_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kNumBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L705)

<a id="rule-b5dcd3b263ae6"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1481)

<a id="rule-012308d3f5519"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1479)

<a id="rule-79408e97ec7fe"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1480)

<a id="rule-d5704b17b6c15"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1482)

<a id="rule-122784e2325e9"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kBlockSize` 取 `Config::kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1484)

<a id="rule-62e321d6ad6d6"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kNumBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1612)

<a id="rule-018e3b09e3726"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。缩放项 `kScaleBlockSize` 取 `Config::kScaleBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1485)

<a id="rule-ffeab911e16df"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransN` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1733)

<a id="rule-d61e9501fbf4a"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransV` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1732)

<a id="rule-4f13eeea98b0e"></a> `::attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。warp 配置 `kNumTilePerWarp` 取 `32 / kTileTransN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1883)

<a id="rule-0fa2b9460e4d4"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L993)

<a id="rule-da046dc9313f1"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L991)

<a id="rule-ee031f0245573"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L992)

<a id="rule-ba0d9fbdb0f00"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L994)

<a id="rule-b593fecc2211e"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kBlockSize` 取 `Config::kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L996)

<a id="rule-40481054faf18"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。块配置 `kNumBlockPerTileN` 取 `kTileN / kBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1115)

<a id="rule-43c984ce54330"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransN` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1233)

<a id="rule-fdc834739a4e9"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。tile 配置 `kTileTransV` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1232)

<a id="rule-5b671dd82ca09"></a> `::attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_，条件分支 (idx >= 256)，前项的 else 分支`。warp 配置 `kNumTilePerWarp` 取 `32 / kTileTransN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L1374)

<a id="rule-0c716825f1d12"></a> `::barrier`。线程数 `kNumThreads` 取 `32`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1163)

<a id="rule-fb82d80d6ebb5"></a> `::batch_pod_with_kv_cache_tensor`。tile 配置 `CTA_TILE_Q_D` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_pod.cu#L338)

<a id="rule-94254da4a762c"></a> `::bcastMultimem`。分支 `条件分支 (alignment%16 == 0)`。warp 配置 `smemSizePerWarp` 取 `ncclTmaShmemScratchWarpSize()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/primitives.cuh#L286)

<a id="rule-06b601ab9f925"></a> `::bcastMultimem`。分支 `条件分支 (alignment%16 == 0)`。尺寸 `tileSize` 取 `UnrollPacks*WARP_SIZE*BytePerPack`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/primitives.cuh#L284)

<a id="rule-f8a310e512686"></a> `::block_merge_sort_kernel`。线程布局 `thread_offset` 取 `static_cast<int>(threadIdx.x) * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L37)

<a id="rule-2217d964c35cf"></a> `::block_merge_sort_kernel`。线程布局 `thread_offset` 取 `static_cast<int>(threadIdx.x) * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L73)

<a id="rule-eb040661177c8"></a> `::block_reduce_kernel`。线程布局 `thread_offset` 取 `tid * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L29)

<a id="rule-45e639ec7df63"></a> `::block_reduce_max_f32`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L89)

<a id="rule-926ee696974d3"></a> `::block_reduce_max_smem`。warp 数 `kNumWarps` 取 `kThreadsPerBlock / kWarpSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L116)

<a id="rule-384da10c1a64a"></a> `::block_reduce_max_smem`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L115)

<a id="rule-4fcd0d3610918"></a> `::block_reduce_sum_256`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 数 `kNumWarps` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L469)

<a id="rule-fc80975cc8984"></a> `::block_reduce_sum_256`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L471)

<a id="rule-ccdae3e306da0"></a> `::block_reduce_sum_f32`。warp 数 `NUM_WARPS` 取 `(NUM_THREADS + WARP_SIZE - 1) / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L70)

<a id="rule-6bbf384813ef6"></a> `::block_reduce_sum_smem`。warp 数 `kNumWarps` 取 `kThreadsPerBlock / kWarpSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L137)

<a id="rule-bf850818f4215"></a> `::block_reduce_sum_smem`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L136)

<a id="rule-1a18eb02fcf5d"></a> `::block_scan_kernel`。线程布局 `thread_offset` 取 `tid * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L27)

<a id="rule-a70630d111319"></a> `::block_sum`。warp 数 `kWarps` 取 `BLOCK_SIZE / kWarpThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L65)

<a id="rule-24e104843c9ab"></a> `::block_sum`。warp 配置 `warp` 取 `threadIdx.x / kWarpThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L67)

<a id="rule-251da7b3dab2b"></a> `::blockwise_count_and_gather_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L669)

<a id="rule-06dfb947db0f2"></a> `::blockwise_count_and_gather_async`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L668)

<a id="rule-718b3485b3d60"></a> `::blockwise_count_and_gather_async`。分支 `条件分支 (num_tokens_per_group_avg <= 8)`。tile 配置 `kTileM` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L672)

<a id="rule-d0cb255a03e23"></a> `::blockwise_count_and_gather_async`。分支 `条件分支 (num_tokens_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 16)`。tile 配置 `kTileM` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L682)

<a id="rule-9e7f606be940e"></a> `::blockwise_count_and_gather_async`。分支 `条件分支 (num_tokens_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 32)`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L692)

<a id="rule-9343496043b3c"></a> `::blockwise_count_and_gather_async`。分支 `条件分支 (num_tokens_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 48)`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L702)

<a id="rule-1a18e7b7b41ad"></a> `::blockwise_count_and_gather_async`。分支 `条件分支 (num_tokens_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 48)，前项的 else 分支，条件分支 (num_tokens_per_group_avg <= 64)`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L712)

<a id="rule-67706e730b711"></a> `::blockwise_count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L732)

<a id="rule-ed40dbb19ab28"></a> `::blockwise_count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L722)

<a id="rule-70e84bc71ede1"></a> `::blockwise_count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L742)

<a id="rule-5dde0beb7a850"></a> `::blockwise_count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L752)

<a id="rule-3ae5707cfa51b"></a> `::blockwise_gather_kernel`。线程布局 `kThreadPerWarp` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L192)

<a id="rule-95ecf133a65f5"></a> `::blockwise_gather_kernel`。分支 `条件分支 (iblock < num_block_for_copy)，前项的 else 分支，条件分支 (idx < 32)，前项的 else 分支，条件分支 (iwarp == 1)，前项的 else 分支，条件分支 (iwarp == 2)，条件分支 (kAssignTask)，条件分支 (kTileM == 8)`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L341)

<a id="rule-16ed1373e403f"></a> `::blockwise_gather_kernel`。分支 `条件分支 (iblock < num_block_for_copy)，前项的 else 分支，条件分支 (idx < 32)，前项的 else 分支，条件分支 (iwarp == 1)，条件分支 (kAssignTask)，条件分支 (kTileM == 8)`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather_for_blockwise.cu#L309)

<a id="rule-424f1b2c843f5"></a> `::cached_notify`。warp 数 `num_warps` 取 `num_threads / 32`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1536)

<a id="rule-35dfc217b5a50"></a> `::cached_notify`。warp 配置 `kNumTMABytesPerWarp` 取 `8192`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1538)

<a id="rule-65864f22bf1a4"></a> `::cached_notify`。线程数 `num_threads` 取 `std::max(128, 32 * num_channels)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1535)

<a id="rule-d9cd9f3a78d0e"></a> `::calcExponent`。MMA 组织 `numMantissa` 取 `23`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L153)

<a id="rule-0f8a028c45a7a"></a> `::calcFloatValue`。MMA 组织 `numMantissa` 取 `23`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L159)

<a id="rule-5a4b20bd1e28b"></a> `::calcMantissa`。MMA 组织 `numMantissa` 取 `23`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L143)

<a id="rule-0e341417d1c7b"></a> `::calcMaxWorkspaceSizeTmaWarpSpecializedMixedInput`。分支 `编译分支 defined(ENABLE_FP4)`。tile 配置 `Ktile` 取 `(std::is_same_v<WeightType, __nv_fp4_e2m1>) ? 256 : 512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L256)

<a id="rule-c5984bd563e6a"></a> `::calcMaxWorkspaceSizeTmaWarpSpecializedMixedInput`。分支 `编译分支 defined(ENABLE_FP4)，前项的 else 分支`。tile 配置 `Ktile` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L258)

<a id="rule-6ede77fb4b0c6"></a> `::calculate_combine_smem_layout_size`。步幅 `token_tail_S2G_stage_stride` 取 `tail_hidden_dim / 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L701)

<a id="rule-473fa70857536"></a> `::cccl_device_binary_search_build_ex`。tile 配置 `items_per_tile` 取 `active_policy_t::items_per_thread * block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/binary_search.cu#L169)

<a id="rule-dd1798ee47a88"></a> `::cccl_device_binary_search_build_ex`。线程数 `block_threads` 取 `active_policy_t::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/binary_search.cu#L168)

<a id="rule-98ea2a24b994f"></a> `::clean_mask_buffer`。线程数 `kNumThreads` 取 `32`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1120)

<a id="rule-79b93466a992a"></a> `::clear_dKVaccum`。块配置 `kBlockN` 取 `Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L157)

<a id="rule-7c71f3611c747"></a> `::clear_dKVaccum`。块配置 `n_block` 取 `blockIdx.x`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L149)

<a id="rule-4ff80d6baa9d3"></a> `::combine`。MMA 组织 `kNumMaxTopk` 取 `11`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1016)

<a id="rule-01209fc42f8fd"></a> `::combine`。MMA 组织 `kNumMaxUnrolls` 取 `4`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1035)

<a id="rule-d488865574fde"></a> `::combine`。warp 数 `kNumCombineForwarderWarps` 取 `24`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L2362)

<a id="rule-f187360f5e989"></a> `::combine`。warp 数 `numDecodeWarps` 取 `hiddenBf16Int4Pad / (kNumRecvUnrolls * 32)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1318)

<a id="rule-2f8fedb3bd755"></a> `::combine`。warp 数 `num_decode_warps` 取 `hidden_bf16_int4_pad / (kNumRecvUnrolls * 32)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L866)

<a id="rule-aac0b246c07a1"></a> `::combine`。warp 配置 `decodeWarpIdx` 取 `__shfl_sync(0xffffffff, warpId % (numDecodeWarps + 1), 0)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1320)

<a id="rule-0fc3c047ac515"></a> `::combine`。warp 配置 `decode_warp_idx` 取 `__shfl_sync(0xffffffff, warp_id % (num_decode_warps + 1), 0)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L868)

<a id="rule-80b22b4753da9"></a> `::combine`。warp 配置 `kNumTMABytesPerForwarderWarp` 取 `9248`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L2364)

<a id="rule-d7c9391abaa97"></a> `::combine`。warp 配置 `kNumTMABytesPerSenderWarp` 取 `16384`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L2363)

<a id="rule-15b95a8724279"></a> `::combine`。参与组或分组 `numWarpGroups` 取 `ceil_div(numExperts, numDeviceSms)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1501)

<a id="rule-9ac395e835764"></a> `::combine`。参与组或分组 `numWarpsPerGroup` 取 `32 / numWarpGroups`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1502)

<a id="rule-98ef61343fed9"></a> `::combine`。参与组或分组 `num_warp_groups` 取 `ceil_div(num_experts, num_device_sms)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1017)

<a id="rule-0579e12eae0ae"></a> `::combine`。参与组或分组 `num_warps_per_group` 取 `32 / num_warp_groups`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1018)

<a id="rule-b86322c514208"></a> `::combine`。流水级数 `kNumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1518)

<a id="rule-f307f2e1b263a"></a> `::combine`。流水级数 `kNumStages` 取 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1034)

<a id="rule-7275804ad00cc"></a> `::combine`。分支 `条件分支 (groupIdx < numGroups)`。warp 配置 `kNumBF16PerWarpBytes` 取 `32 * kNumRecvUnrolls * kNumElemsPerInt4 * 2`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1329)

<a id="rule-8a3128edbbaa3"></a> `::combine`。分支 `条件分支 (groupIdx < numGroups)`。warp 配置 `kNumLogFMTPerWarpBytes` 取 `kNumBF16PerWarpBytes / 16 * 10`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1330)

<a id="rule-404de8fe9d693"></a> `::combine`。分支 `条件分支 (groupIdx < numGroups)`。流水级数 `kNumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1327)

<a id="rule-0c515fa94a149"></a> `::combine`。分支 `条件分支 (group_idx < num_groups)`。warp 配置 `kNumBF16PerWarpBytes` 取 `32 * kNumRecvUnrolls * kNumElemsPerInt4 * 2`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L877)

<a id="rule-859f7fb309a08"></a> `::combine`。分支 `条件分支 (group_idx < num_groups)`。warp 配置 `kNumLogFMTPerWarpBytes` 取 `kNumBF16PerWarpBytes / 16 * 10`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L878)

<a id="rule-475d0149a5f13"></a> `::combine`。分支 `条件分支 (group_idx < num_groups)`。流水级数 `kNumStages` 取 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L875)

<a id="rule-b83477523fd93"></a> `::combine`。分支 `条件分支 (responsibleExpertIdx < numExperts)`。流水级数 `kNumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L1219)

<a id="rule-c46611788da8e"></a> `::combine`。分支 `条件分支 (responsible_expert_idx < num_experts)`。流水级数 `kNumStages` 取 `3`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L689)

<a id="rule-8ad5047f5f880"></a> `::combine`。分支 `条件分支 (warp_role == WarpRole::kNVLSender)，前项的 else 分支，条件分支 (warp_role == WarpRole::kNVLAndRDMAForwarder)`。流水级数 `kNumStages` 取 `2`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L2018)

<a id="rule-f5ac967cf89af"></a> `::combine`。分支 `条件分支 (warp_role == WarpRole::kNVLSender)，前项的 else 分支，条件分支 (warp_role == WarpRole::kNVLAndRDMAForwarder)`。缓冲区 `kNumTMABufferBytesPerStage` 取 `kNumTMALoadBytes * (NUM_MAX_NVL_PEERS + 1) + 16`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L2020)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
