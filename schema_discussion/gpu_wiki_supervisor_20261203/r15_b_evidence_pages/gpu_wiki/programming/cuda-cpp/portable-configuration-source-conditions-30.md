# PORTABLE · 内核配置如何取值（30）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a84d5818149e1"></a> `::fused_sampler_temperature_kernel`。块配置 `cols_per_block` 取 `(cols_raw + kItemsPerThread - 1) / kItemsPerThread * kItemsPerThread`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L113)

<a id="rule-a2bc1f3ed201e"></a> `::fused_sampler_temperature_kernel`。步幅 `kStride` 取 `kThreadsPerBlock * kItemsPerThread`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L151)

<a id="rule-47e16a399aa32"></a> `::fused_sampler_temperature_kernel`。线程布局 `kItemsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L111)

<a id="rule-07ba0587c4714"></a> `::fused_sampler_temperature_kernel`。计数 `kWarpCount` 取 `kThreadsPerBlock / kWarpSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L100)

<a id="rule-f3349aaa60b6a"></a> `::fused_sampler_temperature_sample_entry`。数据类型 `logits_dtype` 取 `(logits.scalar_type() == torch::kFloat32) ? 0 : 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L244)

<a id="rule-dadfd60ac518f"></a> `::fused_scan_topk_kernel`。线程数 `kKeeperThreads` 取 `kMaxTopK / kItemsPerThread`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L176)

<a id="rule-22767c5218349"></a> `::fused_scan_topk_kernel`。线程数 `kLoaderThreads` 取 `kThreadsPerBlock - kKeeperThreads`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L177)

<a id="rule-45c41ba97c808"></a> `::gather_kernel`。线程布局 `kThreadPerWarp` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L184)

<a id="rule-c99342885780c"></a> `::gemm`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L661)

<a id="rule-dea68d793a73f"></a> `::gemm_dispatch`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1342)

<a id="rule-5cb4eca3e67e0"></a> `::gemm_dispatch_sm89`。流水级数 `Stages` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1387)

<a id="rule-1b17e91bf2de7"></a> `::gemm_dispatch_sm89`。线程布局 `kThreadCount` 取 `KT::kThreadCount`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1395)

<a id="rule-ee437eeb57d7b"></a> `::generateKernel`。线程数 `kNumMathThreadsPerGroup` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/compiler.cuh#L143)

<a id="rule-067f7832fb6db"></a> `::generateKernel`。线程数 `kNumTMAThreads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/compiler.cuh#L142)

<a id="rule-b5a6ea2686ef2"></a> `::generate_input`。尺寸 `tile_size` 取 `LOGICAL_WARP_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L137)

<a id="rule-8de7b2edc7e21"></a> `::generate_input`。分支 `条件分支 (LoadAlgorithm == cub::WarpLoadAlgorithm::WARP_LOAD_STRIPED)`。块配置 `FAKE_BLOCK_SIZE` 取 `ITEMS_PER_THREAD * TOTAL_WARPS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L149)

<a id="rule-d21dcdf3a5b8a"></a> `::getDispatchFunctionForSM100`。分支 `编译分支 defined(ENABLE_FP4)，前项的 else 分支`。缩放项 `is_block_scaled` 取 `IsMXFPX`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L77)

<a id="rule-4e2ec2f35a02b"></a> `::getPackedLamportInit`。数量 `kNumElements` 取 `sizeof(PackedType) / sizeof(T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_mnnvl_allreduce.cuh#L183)

<a id="rule-6849152e4f77d"></a> `::getPackedLamportInit`。数量 `kNumElements` 取 `sizeof(PackedType) / sizeof(T)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L152)

<a id="rule-8ce04ff756295"></a> `::getSfOffset`。块配置 `NumBytesPerSfBlock` 取 `NumRowsPerSfBlock * NumColsPerSfBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L405)

<a id="rule-5659fbf376a32"></a> `::getSfOffset`。块配置 `NumColsPerSfBlock` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L403)

<a id="rule-d6f3fb57dfb9b"></a> `::getSfOffset`。块配置 `NumDataBlkColsPerSfBlock` 取 `NumColsPerSfBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L410)

<a id="rule-56022588f6dab"></a> `::getSfOffset`。块配置 `NumDataRowsPerSfBlock` 取 `NumRowsPerSfBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L408)

<a id="rule-e2ad6de15fb12"></a> `::getSfOffset`。块配置 `NumRowsPerSfBlock` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L401)

<a id="rule-0f5abd1301421"></a> `::getSfOffset`。分支 `条件分支 (Layout == tg::SfLayout::Linear)，前项的 else 分支，条件分支 (Layout == tg::SfLayout::R128c4)，前项的 else 分支，条件分支 (Layout == tg::SfLayout::R8c4 &#124;&#124; Layout == tg::SfLayout::R8c16)`。块配置 `NumBytesPerSfBlock` 取 `NumRowsPerSfBlock * NumColsPerSfBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L473)

<a id="rule-b2a5172325d9d"></a> `::getSfOffset`。分支 `条件分支 (Layout == tg::SfLayout::Linear)，前项的 else 分支，条件分支 (Layout == tg::SfLayout::R128c4)，前项的 else 分支，条件分支 (Layout == tg::SfLayout::R8c4 &#124;&#124; Layout == tg::SfLayout::R8c16)`。块配置 `NumColsPerSfBlock` 取 `(Layout == tg::SfLayout::R8c4) ? 4 : 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L472)

<a id="rule-510cdbcb36e23"></a> `::getSfOffset`。分支 `条件分支 (Layout == tg::SfLayout::Linear)，前项的 else 分支，条件分支 (Layout == tg::SfLayout::R128c4)，前项的 else 分支，条件分支 (Layout == tg::SfLayout::R8c4 &#124;&#124; Layout == tg::SfLayout::R8c16)`。块配置 `NumRowsPerSfBlock` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L471)

<a id="rule-bb99add85fb4c"></a> `::get_dispatch_layout`。线程数 `kNumThreads` 取 `256, kNumExpertsPerSM = 4, kNumRanksPerSM = 8`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/layout.cu#L145)

<a id="rule-675f92c268a71"></a> `::get_k_grouped_mn_major_tma_aligned_packed_ue8m0_tensor`。块配置 `block_mn` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L293)

<a id="rule-3f9da16cb8b55"></a> `::get_k_grouped_mn_major_tma_aligned_packed_ue8m0_tensor`。块配置 `block_packed_sf_k` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L294)

<a id="rule-6418a2da72d7a"></a> `::get_k_grouped_mn_major_tma_aligned_packed_ue8m0_tensor`。线程数 `num_threads` 取 `512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L295)

<a id="rule-9e430068c1b9c"></a> `::get_mega_moe_config`。块配置 `block_n` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L257)

<a id="rule-3dd5203e348b5"></a> `::get_mega_moe_config`。块配置 `load_block_m` 取 `block_m / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L258)

<a id="rule-7e107ee8ae8b2"></a> `::get_mega_moe_config`。块配置 `load_block_n` 取 `block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L259)

<a id="rule-b859cd1c92dac"></a> `::get_mega_moe_config`。线程数 `num_dispatch_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L276)

<a id="rule-76948ec1996b8"></a> `::get_mega_moe_config`。线程数 `num_non_epilogue_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L277)

<a id="rule-36277af6a953d"></a> `::get_mn_major_tma_aligned_packed_ue8m0_tensor`。分支 `条件分支 (batched_sf.is_contiguous())`。块配置 `block_mn` 取 `48`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L203)

<a id="rule-98f79881d4e25"></a> `::get_mn_major_tma_aligned_packed_ue8m0_tensor`。分支 `条件分支 (batched_sf.is_contiguous())`。线程数 `num_threads` 取 `512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L204)

<a id="rule-53e0e54a2470b"></a> `::get_mn_major_tma_aligned_packed_ue8m0_tensor`。分支 `条件分支 (batched_sf.is_contiguous())，前项的 else 分支`。块配置 `block_mn` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L229)

<a id="rule-b8a488a8aead3"></a> `::get_mn_major_tma_aligned_packed_ue8m0_tensor`。分支 `条件分支 (batched_sf.is_contiguous())，前项的 else 分支`。块配置 `block_packed_sf_k` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L230)

<a id="rule-6524fa9133f53"></a> `::get_mn_major_tma_aligned_packed_ue8m0_tensor`。分支 `条件分支 (batched_sf.is_contiguous())，前项的 else 分支`。线程数 `num_threads` 取 `512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L231)

<a id="rule-85756cd099ba7"></a> `::get_mn_major_tma_aligned_tensor`。分支 `条件分支 (not batched_sf.is_contiguous())，前项的 else 分支`。块配置 `block_mn` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L136)

<a id="rule-f4ff13f46129a"></a> `::get_mn_major_tma_aligned_tensor`。分支 `条件分支 (not batched_sf.is_contiguous())，前项的 else 分支`。线程数 `num_threads` 取 `512`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_layout.hpp#L137)

<a id="rule-7a682ffaad042"></a> `::get_num_experts_per_wave_for_mega_moe`。块配置 `num_expected_l1_blocks_per_expert` 取 `num_expected_m_blocks * num_l1_n_blocks`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L153)

<a id="rule-8688964d6f1e2"></a> `::get_num_experts_per_wave_for_mega_moe`。块配置 `num_expected_m_blocks` 取 `std::max(ceil_div(static_cast<int>(std::ceil(num_expected_tokens_per_expert)), block_m), 1)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L151)

<a id="rule-621963ee315c2"></a> `::get_num_experts_per_wave_for_mega_moe`。块配置 `num_l1_n_blocks` 取 `(2 * intermediate_hidden) / block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L152)

<a id="rule-446b5615455eb"></a> `::get_pipeline_config_for_mega_moe`。MMA 组织 `num_mma_elem_bytes` 取 `get_num_mma_elem_bytes(mma_kind)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L198)

<a id="rule-9fe8076287151"></a> `::get_pipeline_config_for_mega_moe`。共享内存配置 `smem_a_size_per_stage` 取 `load_block_m * block_k * num_mma_elem_bytes`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L232)

<a id="rule-f6fa5759fb9ae"></a> `::get_pipeline_config_for_mega_moe`。共享内存配置 `smem_b_size_per_stage` 取 `block_n * block_k * num_mma_elem_bytes`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L233)

<a id="rule-0a50e0cf37314"></a> `::get_pipeline_config_for_mega_moe`。共享内存配置 `smem_sfa_per_stage` 取 `is_mma_with_sf(mma_kind) ? sf_block_m * (block_k / gran_k) : 0`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L228)

<a id="rule-1e23ae858703b"></a> `::get_pipeline_config_for_mega_moe`。共享内存配置 `smem_sfb_per_stage` 取 `is_mma_with_sf(mma_kind) ? sf_block_n * (block_k / gran_k) : 0`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L229)

<a id="rule-8e429efc26d50"></a> `::get_pipeline_config_for_mega_moe`。共享内存配置 `smem_size_per_stage` 取 `smem_a_size_per_stage + smem_b_size_per_stage + smem_sfa_per_stage + smem_sfb_per_stage + 2 * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L234)

<a id="rule-7edeb17a7256e"></a> `::get_pipeline_config_for_mega_moe`。块配置 `load_block_m` 取 `block_m / 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L201)

<a id="rule-306fdc1549ff3"></a> `::get_pipeline_config_for_mega_moe`。对齐要求 `kSmemAlignment` 取 `1024`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L195)

<a id="rule-c01b30e437f81"></a> `::get_pipeline_config_for_mega_moe`。屏障 `smem_barriers` 取 `(num_dispatch_warps + kNumEpilogueStages * 2 + num_epilogue_warps * 2) * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L218)

<a id="rule-3eda0a3e76059"></a> `::get_pipeline_config_for_mega_moe`。流水级数 `kNumEpilogueStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L196)

<a id="rule-b227d59b34cf8"></a> `::get_pipeline_config_for_mega_moe`。流水级数 `kNumTMAStoreStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L197)

<a id="rule-62608a086e08a"></a> `::get_pipeline_config_for_mega_moe`。流水级数 `num_stages` 取 `(smem_capacity - smem_fixed) / smem_size_per_stage`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/mega_moe.hpp#L240)

<a id="rule-24ab6d383081c"></a> `::get_tile_shape`。几何形状 `shape_tuple` 取 `enum_to_shape_tuple(Shape_MNK)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm_configs.h#L232)

<a id="rule-c81d19c7a69a6"></a> `::group_gemm_blockwise_fp8_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L376)

<a id="rule-10308c05f6b2d"></a> `::group_gemm_blockwise_fp8_async`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L375)

<a id="rule-af49d27c9a448"></a> `::group_gemm_blockwise_fp8_async`。tile 配置 `kTileS` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L377)

<a id="rule-e0ce341fa19b6"></a> `::group_gemm_blockwise_fp8_async`。参与组或分组 `kWarpgroupM` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L378)

<a id="rule-9602254fb2eea"></a> `::group_gemm_blockwise_fp8_async`。参与组或分组 `kWarpgroupN` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L379)

<a id="rule-18726993f3d56"></a> `::group_gemm_blockwise_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)`。tile 配置 `kTileM` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L385)

<a id="rule-506f10445178a"></a> `::group_gemm_blockwise_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)`。tile 配置 `kTileM` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L393)

<a id="rule-56bac696c020c"></a> `::group_gemm_blockwise_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L401)

<a id="rule-a63515aa3b8a4"></a> `::group_gemm_blockwise_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L409)

<a id="rule-3ff6318664e6b"></a> `::group_gemm_blockwise_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 64)`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L417)

<a id="rule-145c177b368a1"></a> `::group_gemm_blockwise_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L433)

<a id="rule-1e143d4748ace"></a> `::group_gemm_blockwise_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L425)

<a id="rule-a2ef3fa451c24"></a> `::group_gemm_blockwise_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L441)

<a id="rule-c05724bbcd5bc"></a> `::group_gemm_blockwise_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L449)

<a id="rule-3fde14645233a"></a> `::group_gemm_blockwise_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L557)

<a id="rule-f9563fb54ee4b"></a> `::group_gemm_blockwise_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L555)

<a id="rule-6cf1d1d28375a"></a> `::group_gemm_blockwise_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L556)

<a id="rule-a322e8d620ac3"></a> `::group_gemm_blockwise_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。线程数 `kNumThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L662)

<a id="rule-1a0e35cd1cc5b"></a> `::group_gemm_fp8_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L231)

<a id="rule-4a36a583ea3bd"></a> `::group_gemm_fp8_async`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L230)

<a id="rule-6dbf852b573e9"></a> `::group_gemm_fp8_async`。参与组或分组 `kWarpgroupM` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L232)

<a id="rule-8dfe10cf51bde"></a> `::group_gemm_fp8_async`。参与组或分组 `kWarpgroupN` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L233)

<a id="rule-605da098ff7b7"></a> `::group_gemm_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)`。tile 配置 `kTileM` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L241)

<a id="rule-fe6e9b0dbc064"></a> `::group_gemm_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)`。tile 配置 `kTileM` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L248)

<a id="rule-c817bd217a7b2"></a> `::group_gemm_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L255)

<a id="rule-8e5ce6d5d5e64"></a> `::group_gemm_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L262)

<a id="rule-d1752f1ae754d"></a> `::group_gemm_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 64)`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L269)

<a id="rule-11de30e9b6437"></a> `::group_gemm_fp8_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 64)，条件分支 (k <= 192)`。tile 配置 `kTileK` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L271)

<a id="rule-197dc4ed91a48"></a> `::group_gemm_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L294)

<a id="rule-8022cbedb6821"></a> `::group_gemm_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L287)

<a id="rule-03bf959e095b3"></a> `::group_gemm_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L301)

<a id="rule-ce9216c53940e"></a> `::group_gemm_fp8_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_pertensor_fp8.cu#L308)

<a id="rule-2b890916540fa"></a> `::group_gemm_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L233)

<a id="rule-f2aa67fd639ea"></a> `::group_gemm_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L231)

<a id="rule-2538c5510cc89"></a> `::group_gemm_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L232)

<a id="rule-1aeb41766b6e0"></a> `::group_gemm_fp8_kernel`。分支 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。线程数 `kNumThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L324)

<a id="rule-ed8e1f0388c4b"></a> `::group_gemm_fp8_multistage_async`。tile 配置 `kTileK` 取 `decltype(tile_k_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L263)

<a id="rule-07a1ac57d861f"></a> `::group_gemm_fp8_multistage_async`。tile 配置 `kTileM` 取 `decltype(tile_m_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L262)

<a id="rule-1b1e678c9f7c0"></a> `::group_gemm_fp8_multistage_async`。tile 配置 `kTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L257)

<a id="rule-812818c968671"></a> `::group_gemm_fp8_multistage_async`。tile 配置 `num_tile_n` 取 `(n + kTileN - 1) / kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L258)

<a id="rule-477887d6f1ec2"></a> `::group_gemm_fp8_multistage_async`。块配置 `kMinBlocks` 取 `MultistageLaunchPolicy<kTileM, kTileK, kStage>::kMinBlocks`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L265)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
