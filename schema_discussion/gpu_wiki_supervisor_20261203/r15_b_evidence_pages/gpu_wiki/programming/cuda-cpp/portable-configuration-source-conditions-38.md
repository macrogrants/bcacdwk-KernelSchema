# PORTABLE · 内核配置如何取值（38）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a0431235aa6d0"></a> `::update_state_simple`。分支 `条件分支 (DIM_PER_CTA >= warpSize)`。线程布局 `elemsPerThreadEpilogue` 取 `DIM_PER_CTA / warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L519)

<a id="rule-44930f3762c5f"></a> `::vbias_reduce_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kBlockDim` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L497)

<a id="rule-e7aad7aaaf0d1"></a> `::vbias_reduce_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `kSamplePerBlock` 取 `kStemBlockSize / kStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L496)

<a id="rule-abce0e395fd94"></a> `::vbias_reduce_kernel`。分支 `编译分支 SRC_STEM_STEM_KERNELS_CUH_`。块配置 `num_stem_blocks` 取 `k_padded_len / kStemBlockSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L533)

<a id="rule-ea923a8d06cc6"></a> `::vectorized_combine_impl`。分支 `条件分支 (QuantMode == MoeA2ACombineQuantMode::NONE)，前项的 else 分支`。线程数 `threads_per_sf` 取 `sf_vec_size / elems_per_vec`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L769)

<a id="rule-543ba39d8836b"></a> `::vosplit_compute_pv`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_KV_FULL` 取 `CTA_TILE_KV / 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2728)

<a id="rule-a617ba992ddd5"></a> `::vosplit_compute_pv`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2724)

<a id="rule-68dbb39dd59ce"></a> `::vosplit_compute_pv`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2727)

<a id="rule-cbd3122a46fb1"></a> `::vosplit_compute_pv`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。tile 配置 `VO_COLS_PER_TILE` 取 `16 / upcast_size<DTypeKV>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2730)

<a id="rule-889cbe26c453e"></a> `::vosplit_compute_pv`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。warp 配置 `NUM_MMA_D_VO_PER_WARP` 取 `KTraits::NUM_MMA_D_VO_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2726)

<a id="rule-4a83d68232fa2"></a> `::vosplit_compute_pv`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。步幅 `UPCAST_STRIDE_V` 取 `KTraits::UPCAST_STRIDE_V`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2729)

<a id="rule-f2fb81679cafd"></a> `::vosplit_softmax_store_p`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2619)

<a id="rule-29f2a0f4f9d17"></a> `::vosplit_softmax_store_p`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2618)

<a id="rule-7f8f3c8bdbab5"></a> `::vosplit_softmax_store_p`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2622)

<a id="rule-dc20eccfd37df"></a> `::vosplit_softmax_store_p`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。warp 数 `NUM_WARPS_KV` 取 `KTraits::NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2621)

<a id="rule-2a1acf656da90"></a> `::vosplit_softmax_store_p`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2620)

<a id="rule-aaf76945a8381"></a> `::vosplit_write_o`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。MMA 组织 `NUM_MMA_Q` 取 `KTraits::NUM_MMA_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2804)

<a id="rule-995affd2163c9"></a> `::vosplit_write_o`。分支 `编译分支 (__CUDA_ARCH__ < 800)`。warp 配置 `NUM_MMA_D_VO_PER_WARP` 取 `KTraits::NUM_MMA_D_VO_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2805)

<a id="rule-aad458a64546b"></a> `::wait_and_repack_tmp_to_dst`。分支 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 900`。线程布局 `kElemsPerThread` 取 `kCols / (kNumThreads / BrOrBc)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/tma.cuh#L253)

<a id="rule-75a6067179c80"></a> `::warp_merge_sort_kernel`。warp 配置 `warp_id` 取 `tid / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L43)

<a id="rule-e4b9e31b64c2a"></a> `::warp_merge_sort_kernel`。warp 配置 `warp_id` 取 `tid / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L106)

<a id="rule-30548ed2e53af"></a> `::warp_merge_sort_kernel`。warp 配置 `warp_offset` 取 `LOGICAL_WARP_THREADS * ITEMS_PER_THREAD * warp_id`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L58)

<a id="rule-aef9cf2dde202"></a> `::warp_merge_sort_kernel`。warp 配置 `warp_offset` 取 `LOGICAL_WARP_THREADS * ITEMS_PER_THREAD * warp_id`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L122)

<a id="rule-07ac7aef1e1b1"></a> `::warp_merge_sort_kernel`。线程布局 `thread_offset` 取 `warp_offset + warp_sort.get_linear_tid() * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L59)

<a id="rule-c022f7d8501e2"></a> `::warp_merge_sort_kernel`。线程布局 `thread_offset` 取 `warp_offset + warp_sort.get_linear_tid() * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L123)

<a id="rule-25177eb4ca19b"></a> `::warp_reduce`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/warp_reduce_base.cuh#L28)

<a id="rule-0bf5f06468737"></a> `::warp_reduce_max`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L471)

<a id="rule-96ce8795d6e20"></a> `::warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128_async`。分支 `条件分支 (block_size == 32)`。块配置 `kBlockSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L266)

<a id="rule-62a96d2a0e23a"></a> `::warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128_async`。分支 `条件分支 (block_size == 32)，前项的 else 分支，条件分支 (block_size == 64)`。块配置 `kBlockSize` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L285)

<a id="rule-5f6c2bf09d4f6"></a> `::warp_spec_with_kvcache_blocksparse_qpertoken_perhead_kvpertensor_fp8_dim128_async`。分支 `条件分支 (block_size == 32)`。块配置 `kBlockSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L215)

<a id="rule-f53ad480a5185"></a> `::warp_spec_with_kvcache_blocksparse_qpertoken_perhead_kvpertensor_fp8_dim128_async`。分支 `条件分支 (block_size == 32)，前项的 else 分支，条件分支 (block_size == 64)`。块配置 `kBlockSize` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L234)

<a id="rule-575c41293266f"></a> `::warp_spec_with_kvcache_dim128_async`。分支 `条件分支 (block_size == 32)`。块配置 `kBlockSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_dim128.cu#L102)

<a id="rule-51f8026fce7fd"></a> `::warp_spec_with_kvcache_dim128_async`。分支 `条件分支 (block_size == 32)，前项的 else 分支，条件分支 (block_size == 64)`。块配置 `kBlockSize` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_dim128.cu#L109)

<a id="rule-0f7f59628a72a"></a> `::warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128_async`。分支 `条件分支 (block_size == 32)`。块配置 `kBlockSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L231)

<a id="rule-4c616a7494fce"></a> `::warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128_async`。分支 `条件分支 (block_size == 32)，前项的 else 分支，条件分支 (block_size == 64)`。块配置 `kBlockSize` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L239)

<a id="rule-92b89ceb627c6"></a> `::warp_spec_with_kvcache_qpertoken_perhead_kvpertensor_fp8_dim128_async`。分支 `条件分支 (block_size == 32)`。块配置 `kBlockSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L205)

<a id="rule-b4e52722f3143"></a> `::warp_spec_with_kvcache_qpertoken_perhead_kvpertensor_fp8_dim128_async`。分支 `条件分支 (block_size == 32)，前项的 else 分支，条件分支 (block_size == 64)`。块配置 `kBlockSize` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L212)

<a id="rule-967ed7163fb1b"></a> `::writeSF`。线程数 `NumThreadsPerSF` 取 `VecSize / ElementsPerThread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1079)

<a id="rule-ab03fb6e179bb"></a> `::write_layer_input`。warp 配置 `warp_id` 取 `tid / kWarpThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L171)

<a id="rule-2843280f9f552"></a> `::write_layer_input`。线程数 `p2_threads` 取 `BLOCK_SIZE - kWarpThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L177)

<a id="rule-2772428e128db"></a> `::write_o`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L747)

<a id="rule-8a3180e6b6b6c"></a> `::write_o`。分支 `编译分支 FLASHINFER_MLA_FA2_CUH_`。步幅 `UPCAST_STRIDE_FINAL_O` 取 `KTraits::UPCAST_STRIDE_FINAL_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L749)

<a id="rule-a600ba3b60ca4"></a> `::write_o_`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。步幅 `UPCAST_STRIDE_O` 取 `KTraits::UPCAST_STRIDE_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L82)

<a id="rule-fece61fe2d982"></a> `::write_o_reg_gmem`。步幅 `UPCAST_STRIDE_O` 取 `KTraits::UPCAST_STRIDE_O`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1590)

<a id="rule-0309aaec6d485"></a> `::write_result_to_gmem`。tile 配置 `int4_per_tile_line` 取 `BLOCK_N * sizeof(__nv_bfloat16) / sizeof(int4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L41)

<a id="rule-07989296730f4"></a> `::write_result_to_gmem`。warp 数 `num_warps` 取 `NUM_WARPS_PER_BLOCK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L44)

<a id="rule-66943a417d082"></a> `::ws_hgemm_naive_cute`。块配置 `block_size` 取 `GEMM_Traits::kAllThread`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L476)

<a id="rule-b12a003ee6ccd"></a> `::zero_kv_rows`。线程布局 `kItemPerThread` 取 `16 / sizeof(CacheT)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/rope.cu#L69)

<a id="rule-3504415c93db0"></a> `ALIGN_256`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L44)

<a id="rule-5ac3f6b1cf162"></a> `ALIGN_256`。warp 配置 `WARP_MASK` 取 `0xffffffff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L45)

<a id="rule-7af45a93dfc99"></a> `AgentAdjacentDifferencePolicy`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L36)

<a id="rule-5e7f5946888a0"></a> `AgentAdjacentDifferencePolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L35)

<a id="rule-2cc0a41552150"></a> `AgentAdjacentDifferencePolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L34)

<a id="rule-9c7debc10d82b"></a> `AgentBatchMemcpy::BatchMemcpyWLEVBuffers`。warp 数 `warps_per_block` 取 `BLOCK_THREADS / warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L845)

<a id="rule-5414a3c33aadf"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。warp 配置 `WARP_LEVEL_THRESHOLD` 取 `AgentMemcpySmallBuffersPolicyT::WARP_LEVEL_THRESHOLD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L517)

<a id="rule-f466c325a5855"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。块配置 `BLOCK_LEVEL_THRESHOLD` 取 `AgentMemcpySmallBuffersPolicyT::BLOCK_LEVEL_THRESHOLD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L519)

<a id="rule-ccdc7b09f46cc"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。块配置 `BLOCK_LEVEL_TILE_SIZE` 取 `AgentMemcpySmallBuffersPolicyT::BLOCK_LEVEL_TILE_SIZE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L510)

<a id="rule-cace5230c087a"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。线程布局 `BLEV_BUFFERS_PER_THREAD` 取 `BUFFERS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L515)

<a id="rule-474e2ccdedc50"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。线程布局 `BUFFERS_PER_THREAD` 取 `AgentMemcpySmallBuffersPolicyT::BUFFERS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L504)

<a id="rule-0c88ca9dc0867"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。线程布局 `TLEV_BUFFERS_PER_THREAD` 取 `BUFFERS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L514)

<a id="rule-53c409fe42de4"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。线程布局 `TLEV_BYTES_PER_THREAD` 取 `AgentMemcpySmallBuffersPolicyT::TLEV_BYTES_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L505)

<a id="rule-61d0180f2ba2d"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。线程数 `BLOCK_THREADS` 取 `AgentMemcpySmallBuffersPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L503)

<a id="rule-bd37906b5d3e4"></a> `AgentBatchMemcpy::namespace detail::batch_memcpy`。缓冲区 `BUFFERS_PER_BLOCK` 取 `BUFFERS_PER_THREAD * BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L513)

<a id="rule-6b8b0131f20d1"></a> `AgentBatchMemcpyPolicy::namespace detail::batch_memcpy`。warp 配置 `WARP_LEVEL_THRESHOLD` 取 `WarpLevelThreshold`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L476)

<a id="rule-77cd19b6e277b"></a> `AgentBatchMemcpyPolicy::namespace detail::batch_memcpy`。块配置 `BLOCK_LEVEL_THRESHOLD` 取 `BlockLevelThreshold`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L477)

<a id="rule-ee86ee3285b3a"></a> `AgentBatchMemcpyPolicy::namespace detail::batch_memcpy`。块配置 `BLOCK_LEVEL_TILE_SIZE` 取 `BlockLevelTileSize`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L474)

<a id="rule-5be0b4425b01e"></a> `AgentBatchMemcpyPolicy::namespace detail::batch_memcpy`。线程布局 `BUFFERS_PER_THREAD` 取 `BuffersPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L465)

<a id="rule-6b0bff3589084"></a> `AgentBatchMemcpyPolicy::namespace detail::batch_memcpy`。线程布局 `TLEV_BYTES_PER_THREAD` 取 `TlevBytesPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L469)

<a id="rule-a244a13f521f3"></a> `AgentBatchMemcpyPolicy::namespace detail::batch_memcpy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L463)

<a id="rule-14a820e534cfc"></a> `AgentDifference`。tile 配置 `ITEMS_PER_TILE` 取 `Policy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L76)

<a id="rule-21d783a15e251"></a> `AgentDifference`。共享内存配置 `SHARED_MEMORY_SIZE` 取 `static_cast<int>(sizeof(TempStorage))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L77)

<a id="rule-fc5571390372b"></a> `AgentDifference`。线程布局 `ITEMS_PER_THREAD` 取 `Policy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L75)

<a id="rule-4061478a99705"></a> `AgentDifference`。线程数 `BLOCK_THREADS` 取 `Policy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L74)

<a id="rule-75c8c8bdfe5a5"></a> `AgentDifferenceInit`。线程数 `BLOCK_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L211)

<a id="rule-bfec47f58f06f"></a> `AgentHistogram`。tile 配置 `tile_pixels` 取 `pixels_per_thread * block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L185)

<a id="rule-6785f6bd1c104"></a> `AgentHistogram`。tile 配置 `tile_samples` 取 `samples_per_thread * block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L186)

<a id="rule-a44f879dd72f3"></a> `AgentHistogram`。线程布局 `pixels_per_thread` 取 `AgentHistogramPolicyT::PIXELS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L182)

<a id="rule-e0f0f527bfea2"></a> `AgentHistogram`。线程布局 `samples_per_thread` 取 `pixels_per_thread * NumChannels`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L183)

<a id="rule-a7231062c8d14"></a> `AgentHistogram`。线程布局 `vecs_per_thread` 取 `samples_per_thread / vec_size`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L184)

<a id="rule-b37508fae5758"></a> `AgentHistogram`。线程数 `block_threads` 取 `AgentHistogramPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L181)

<a id="rule-407d64c59c4df"></a> `AgentHistogramPolicy`。线程布局 `PIXELS_PER_THREAD` 取 `PixelsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L77)

<a id="rule-12c4cd4595b2c"></a> `AgentHistogramPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L75)

<a id="rule-24cbb7158c26f"></a> `AgentLauncher::namespace cuda_cub::core::detail`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。块配置 `MAX_SHMEM_PER_BLOCK` 取 `48 * 1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/agent_launcher.h#L83)

<a id="rule-6f504d631f1bb"></a> `AgentMerge`。tile 配置 `ITEMS_PER_TILE` 取 `Policy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L449)

<a id="rule-b0264a5e5e5cf"></a> `AgentMerge`。线程布局 `ITEMS_PER_THREAD` 取 `Policy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L448)

<a id="rule-9c0db603ea0d3"></a> `AgentMerge`。线程数 `BLOCK_THREADS` 取 `Policy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L447)

<a id="rule-b6484a5477bc0"></a> `AgentMerge::Process`。tile 配置 `num_tiles` 取 `static_cast<int>(gridDim.x)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L703)

<a id="rule-ad0bf14fde02a"></a> `AgentMerge::Process`。tile 配置 `tile_idx` 取 `static_cast<int>(blockIdx.x)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L702)

<a id="rule-56b454dd3f458"></a> `AgentMergeSortPolicy`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L37)

<a id="rule-8b7f8ddcfa584"></a> `AgentMergeSortPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L36)

<a id="rule-f1dcadb9a6caa"></a> `AgentMergeSortPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L35)

<a id="rule-677bc54232677"></a> `AgentRadixSortDownsweep`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_downsweep.cuh#L171)

<a id="rule-b01ee91e6b96e"></a> `AgentRadixSortDownsweep`。线程布局 `BINS_TRACKED_PER_THREAD` 取 `BlockRadixRankT::BINS_TRACKED_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_downsweep.cuh#L191)

<a id="rule-b7e33bb6f5c3e"></a> `AgentRadixSortDownsweep`。线程布局 `ITEMS_PER_THREAD` 取 `AgentRadixSortDownsweepPolicy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_downsweep.cuh#L169)

<a id="rule-8bace75feed13"></a> `AgentRadixSortDownsweep`。线程数 `BLOCK_THREADS` 取 `AgentRadixSortDownsweepPolicy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_downsweep.cuh#L168)

<a id="rule-77541ec248dbd"></a> `AgentRadixSortExclusiveSumPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L72)

<a id="rule-e713a9d0ece3c"></a> `AgentRadixSortHistogram`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L110)

<a id="rule-7c8e5a19b6e72"></a> `AgentRadixSortHistogram`。线程布局 `ITEMS_PER_THREAD` 取 `AgentRadixSortHistogramPolicy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L108)

<a id="rule-8895e9922e8b9"></a> `AgentRadixSortHistogram`。线程数 `BLOCK_THREADS` 取 `AgentRadixSortHistogramPolicy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L109)

<a id="rule-0301f385fe74d"></a> `AgentRadixSortHistogramPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L43)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
