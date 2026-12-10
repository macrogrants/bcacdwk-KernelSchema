# PORTABLE · 内核配置如何取值（29）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-bea6cd2c4a442"></a> `::dispatch`。参与组或分组 `kNumMaxWarpGroups` 取 `32`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L108)

<a id="rule-fff23fd59d829"></a> `::dispatch`。参与组或分组 `numWarpGroups` 取 `ceil_div(numExperts, numDeviceSms)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L640)

<a id="rule-3aec41ff2ec55"></a> `::dispatch`。参与组或分组 `numWarpsPerGroup` 取 `32 / numWarpGroups`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L641)

<a id="rule-12d173df88ff8"></a> `::dispatch`。参与组或分组 `num_warp_groups` 取 `ceil_div(num_experts, num_device_sms)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L403)

<a id="rule-87f55e381b625"></a> `::dispatch`。参与组或分组 `num_warps_per_group` 取 `32 / num_warp_groups`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L404)

<a id="rule-abc6118d6d4e1"></a> `::dispatch`。缩放项 `numScales` 取 `kHidden / kNumPerChannels`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L433)

<a id="rule-0d34f0aecf5ae"></a> `::dispatch`。缩放项 `num_scales` 取 `kHidden / kNumPerChannels`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L96)

<a id="rule-f4004e4f0cdbe"></a> `::dispatchMoeGemmToCutlass`。几何形状 `tile_shape_k` 取 `128 * 8 / cutlass::sizeof_bits<T>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L402)

<a id="rule-724d9779aaf17"></a> `::dispatch_gemm_to_cutlass`。分支 `条件分支 (is_valid_pre_hopper)`。几何形状 `tile_shape_k` 取 `128 * 8 / cutlass::sizeof_bits<ActivationType>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L333)

<a id="rule-c401b3b6e02ac"></a> `::doGatedActivationKernel`。线程布局 `ACTIVATION_ELEM_PER_THREAD` 取 `128 / sizeof_bits<ActivationOutputType>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2067)

<a id="rule-58ef4fc3c291d"></a> `::encode_state_replay_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L562)

<a id="rule-a8a2f8309df81"></a> `::encode_state_replay_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。warp 数 `NUM_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L558)

<a id="rule-ba62976719a4b"></a> `::encode_state_replay_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。warp 配置 `M_PER_WARP` 取 `D_PER_CTA / NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L559)

<a id="rule-f8cb937c11660"></a> `::encode_state_replay_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。线程布局 `D_ROWS_PER_THREAD` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L579)

<a id="rule-2fa34eabc89f1"></a> `::expected_value_test`。数量 `num_samples` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/uniformity.pass.cpp#L285)

<a id="rule-08eb80151676e"></a> `::fast_topk_cuda_v4`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900`。cluster 配置 `ENABLE_CLUSTER_SAFETY` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L112)

<a id="rule-239103233753a"></a> `::fast_topk_cuda_v4`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_，编译分支 !defined(__CUDA_ARCH__) &#124;&#124; __CUDA_ARCH__ >= 900`。块配置 `block_id` 取 `cluster.block_rank()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L109)

<a id="rule-65751cf11c4a1"></a> `::ffpa_attn_forward`。分支 `编译分支 ENABLE_FFPA_CUDA_IMPL`。流水级数 `stages_i` 取 `static_cast<int>(stages)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/ffpa_attn_api.cc#L36)

<a id="rule-b8404c6ccca17"></a> `::fill_pdl`。分支 `编译分支 TEST_LAUNCH == 0`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L764)

<a id="rule-0ff365e40f2f1"></a> `::fill_pdl`。分支 `编译分支 TEST_LAUNCH == 0`。线程数 `block_threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L763)

<a id="rule-fbb7a9dbdc8bb"></a> `::fill_pdl_kernel`。分支 `编译分支 TEST_LAUNCH == 0`。尺寸 `tile_size` 取 `ItemsPerPthread * BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L744)

<a id="rule-52fc2e3dc4642"></a> `::fill_striped`。warp 数 `warps_in_block` 取 `BlockThreads / LogicalWarpThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/fill_striped.h#L52)

<a id="rule-23430e277a298"></a> `::fill_striped`。warp 配置 `items_per_warp` 取 `LogicalWarpThreads * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/fill_striped.h#L53)

<a id="rule-54ae73a01361b"></a> `::fill_striped`。warp 配置 `warp_offset_val` 取 `items_per_warp * warp_id`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/fill_striped.h#L58)

<a id="rule-e17a7cfe80d58"></a> `::fill_timing`。warp 数 `warps_per_block` 取 `threads / kWarpSize`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L457)

<a id="rule-9e7a7d5c331d8"></a> `::finalizeKernelVecLoad`。线程布局 `FINALIZE_ELEM_PER_THREAD` 取 `128 / cutlass::sizeof_bits<Type>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L818)

<a id="rule-4f406f9db21ea"></a> `::flash_attn_cute_kernel`。块配置 `BlockKV` 取 `FlashAttnConfig_::BlockKV`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L98)

<a id="rule-017234147649b"></a> `::flash_attn_cute_kernel`。块配置 `BlockQO` 取 `FlashAttnConfig_::BlockQO`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L97)

<a id="rule-e8b3e9964cecd"></a> `::flash_attn_mma_stages_split_q`。tile 配置 `Q_tile_id` 取 `blockIdx.x`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2200)

<a id="rule-1a959a27cac53"></a> `::flash_attn_mma_stages_split_q`。warp 配置 `warp_KV` 取 `0`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2205)

<a id="rule-25427a122b050"></a> `::flash_attn_mma_stages_split_q`。warp 配置 `warp_QP` 取 `warp_id`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2204)

<a id="rule-d65afe89f8cbc"></a> `::flash_attn_mma_stages_split_q`。warp 配置 `warp_id` 取 `tid / WARP_SIZE`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2202)

<a id="rule-959569246be51"></a> `::flash_attn_mma_stages_split_q`。尺寸 `KV_tile_size` 取 `Bc * (kHeadDim + kPad)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2234)

<a id="rule-ca218d50eac88"></a> `::flash_attn_mma_stages_split_q`。尺寸 `Q_tile_size` 取 `Br * (kHeadDim + kPad)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2233)

<a id="rule-64a7e9b5da06b"></a> `::flash_attn_mma_stages_split_q`。线程数 `kNumThreads` 取 `WARP_SIZE * kMmaTileSeqLenQ * kMmaTileSeqLenK`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2191)

<a id="rule-7eba31c1490db"></a> `::flash_fwd_mla_combine_kernel`。warp 配置 `warp_idx` 取 `threadIdx.x / 32`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L28)

<a id="rule-bd77b475b3255"></a> `::flash_fwd_mla_combine_kernel`。块配置 `h_block_idx` 取 `blockIdx.z`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L27)

<a id="rule-33fc406356454"></a> `::flash_fwd_mla_combine_kernel`。线程布局 `ELEMS_PER_THREAD` 取 `HEAD_DIM_V / (32*4)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L63)

<a id="rule-1e0fa72dec6b6"></a> `::flash_fwd_mla_combine_kernel`。线程布局 `NUM_LSE_PER_THREAD` 取 `cute::ceil_div(MAX_SPLITS, 32)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L73)

<a id="rule-3f5af6ca25108"></a> `::fp4_bmm_impl`。对齐要求 `alignment` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_gemm_cutlass.cu#L141)

<a id="rule-34775d4cb86d4"></a> `::fp8_fp4_mqa_logits`。分支 `编译分支 DG_TENSORMAP_COMPATIBLE`。块配置 `block_kv` 取 `256`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/attention.hpp#L161)

<a id="rule-bf69aa599212b"></a> `::fp8_fp4_mqa_logits`。分支 `编译分支 DG_TENSORMAP_COMPATIBLE`。块配置 `block_q` 取 `block_qh / num_heads`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/attention.hpp#L162)

<a id="rule-998d7c47e8d18"></a> `::fp8_fp4_mqa_logits`。分支 `编译分支 DG_TENSORMAP_COMPATIBLE`。块配置 `block_qh` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/attention.hpp#L160)

<a id="rule-0d780b8eff8a3"></a> `::fp8_fp4_mqa_logits`。分支 `编译分支 DG_TENSORMAP_COMPATIBLE`。对齐要求 `stride_logits_alignment` 取 `1024 / static_cast<int>(c10::elementSize(logits_dtype))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/attention.hpp#L168)

<a id="rule-6c851b02cf0c6"></a> `::fp8_fp4_paged_mqa_logits`。分支 `编译分支 DG_TENSORMAP_COMPATIBLE`。对齐要求 `stride_logits_alignment` 取 `1024 / static_cast<int>(c10::elementSize(logits_dtype))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/attention.hpp#L376)

<a id="rule-18b5beff69518"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L87)

<a id="rule-439821b822b3a"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L88)

<a id="rule-cba4929ffdcee"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。几何形状 `SHAPE_K_SCALES` 取 `ceil_div(SHAPE_K, BLOCK_K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L90)

<a id="rule-94139bccde2ad"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。寄存器项 `kNumMathRegisters` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L187)

<a id="rule-8ea716d028268"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。寄存器项 `kNumTMARegisters` 取 `40`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L186)

<a id="rule-5e2cc6cdd42e3"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。数量 `kNumIterations` 取 `ceil_div(SHAPE_K, kFullKOfAllStages)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L101)

<a id="rule-589e14c786ccc"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。流水级数 `kFullKOfAllStages` 取 `kNumStages * BLOCK_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L97)

<a id="rule-090cd4228b2de"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。线程数 `kNumMathThreads` 取 `kNumThreads - kNumTMAThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L100)

<a id="rule-84e5af05942e1"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。缩放项 `SMEM_SCALES_A_SIZE_PER_STAGE` 取 `BLOCK_M * sizeof(float)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L89)

<a id="rule-945bb58e12b63"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。缩放项 `kMustUseUniformedScaleB` 取 `(BLOCK_K % BLOCK_N == 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L85)

<a id="rule-8b5db36d7954a"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))，条件分支 (threadIdx.x >= kNumMathThreads)，前项的 else 分支`。流水级数 `kHasDivisibleStages` 取 `std::is_same_v<decltype(type), DivisibleK>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L301)

<a id="rule-5433a1ff5199c"></a> `::fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))，条件分支 (threadIdx.x >= kNumMathThreads)，条件分支 (threadIdx.x == kNumMathThreads)`。流水级数 `kHasDivisibleStages` 取 `std::is_same_v<decltype(type), DivisibleK>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L202)

<a id="rule-182ff74eb1ded"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L464)

<a id="rule-cefad2efee119"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(__nv_fp8_e4m3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L465)

<a id="rule-e40efd3f086c7"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。几何形状 `SHAPE_K_SCALES` 取 `ceil_div(SHAPE_K, BLOCK_K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L471)

<a id="rule-e6083de683af9"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumMathRegisters` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L568)

<a id="rule-e081c605f8054"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。寄存器项 `kNumTMARegisters` 取 `40`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L567)

<a id="rule-5ce20d042c053"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。数量 `kNumIterations` 取 `ceil_div(SHAPE_K, kFullKOfAllStages)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L481)

<a id="rule-bebb4a35959ae"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kFullKOfAllStages` 取 `kNumStages * BLOCK_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L477)

<a id="rule-c77ac7efa8b6c"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)`。线程数 `kNumMathThreads` 取 `kNumThreads - kNumTMAThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L480)

<a id="rule-eb1ba239afda9"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (threadIdx.x >= kNumMathThreads)，前项的 else 分支`。流水级数 `kHasDivisibleStages` 取 `std::is_same_v<decltype(type), DivisibleK>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L679)

<a id="rule-2bcace722d8ae"></a> `::fp8_gemm_kernel_swapAB`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (threadIdx.x >= kNumMathThreads)，条件分支 (threadIdx.x == kNumMathThreads)`。流水级数 `kHasDivisibleStages` 取 `std::is_same_v<decltype(type), DivisibleK>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L583)

<a id="rule-df09b7ac0e0d6"></a> `::fp8_grouped_gemm_run`。分支 `条件分支 (internal_quantize_a)`。线程数 `NumThreads` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1515)

<a id="rule-3b28398a257e1"></a> `::fuse_allreduce_rmsnorm_high_throughput_async`。分支 `条件分支 (hidden_size == 4096)`。线程布局 `kNumThreadPerBlcok` 取 `512`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_high_throughput.cu#L110)

<a id="rule-8a4ca8bd9834c"></a> `::fuse_allreduce_rmsnorm_high_throughput_async`。分支 `条件分支 (hidden_size == 4096)，前项的 else 分支，条件分支 (hidden_size == 5120)`。线程布局 `kNumThreadPerBlcok` 取 `640`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_high_throughput.cu#L124)

<a id="rule-bad8c2803be99"></a> `::fuse_allreduce_rmsnorm_high_throughput_async`。分支 `条件分支 (hidden_size == 4096)，前项的 else 分支，条件分支 (hidden_size == 5120)，前项的 else 分支，条件分支 (hidden_size == 7168)`。线程布局 `kNumThreadPerBlcok` 取 `896`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_high_throughput.cu#L138)

<a id="rule-54398eb5f3095"></a> `::fuse_moe_blockwise_entry`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L583)

<a id="rule-0e999b9100ebe"></a> `::fuse_moe_cp_async_entry`。tile 配置 `kGemmTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L223)

<a id="rule-3a1e4af4dcb22"></a> `::fuse_moe_cp_async_entry`。tile 配置 `kMinTileM` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L222)

<a id="rule-d5ef978a59e91"></a> `::fuse_moe_entry`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L391)

<a id="rule-79dbf865c7d79"></a> `::fusedQKNormRopeKernel`。分支 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_`。线程布局 `numElemsPerThread` 取 `head_dim / THREADS_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L335)

<a id="rule-5e28b3cca1b39"></a> `::fusedQKNormRopeKernel`。分支 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_`。线程布局 `numFloat2PerThread` 取 `numElemsPerThread / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L337)

<a id="rule-8157a8eaf9988"></a> `::fused_allreduce_allgather_opt_bytes1_multi`。分支 `条件分支 (block_size_y > local_tp_size)，条件分支 (ofst_copy + base_data_idx < num_elems)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3022)

<a id="rule-3f6e809580a61"></a> `::fused_allreduce_allgather_opt_bytes1_multicast_single`。分支 `条件分支 (block_size_y > local_tp_size)，条件分支 (ofst_copy + base_data_idx < num_elems)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2679)

<a id="rule-ad0f051971988"></a> `::fused_allreduce_allgather_opt_bytes2`。分支 `条件分支 (block_size_y > local_tp_size)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3341)

<a id="rule-21ec22be0c50a"></a> `::fused_allreduce_rmsnorm_kernel`。warp 配置 `iwarp` 取 `threadIdx.x / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_high_throughput.cu#L32)

<a id="rule-beff2c1ede2ef"></a> `::fused_allreduce_rmsnorm_kernel`。warp 配置 `kNumWarp` 取 `kNumThreadPerBlcok / 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_high_throughput.cu#L22)

<a id="rule-38c1d2db73049"></a> `::fused_reducescatter_allreduce_opt_bytes1_multi`。分支 `条件分支 (args.use_multicast)，前项的 else 分支，条件分支 (block_size_y > local_tp_size)，条件分支 (ofst_copy_in + base_data_idx < num_elems)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4164)

<a id="rule-e532fa3ba9035"></a> `::fused_reducescatter_allreduce_opt_bytes1_multi`。分支 `条件分支 (args.use_multicast)，条件分支 (block_size_y > local_tp_size)，条件分支 (ofst_copy + base_data_idx < num_elems)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4114)

<a id="rule-a5283cdaaafba"></a> `::fused_reducescatter_allreduce_opt_bytes1_multicast_single`。分支 `条件分支 (block_size_y > local_tp_size)，条件分支 (ofst_copy + base_data_idx < num_elems)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3846)

<a id="rule-5f926acee44ca"></a> `::fused_reducescatter_allreduce_opt_bytes2`。分支 `条件分支 (args.use_multicast)，前项的 else 分支，条件分支 (block_size_y > local_tp_size)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4442)

<a id="rule-b104491c883ed"></a> `::fused_reducescatter_allreduce_opt_bytes2`。分支 `条件分支 (args.use_multicast)，条件分支 (block_size_y > local_tp_size)`。步幅 `stride_dp_size` 取 `floor_div<local_tp_size>(block_size_y)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4396)

<a id="rule-85edcf9b1d273"></a> `::fused_rmsnorm_with_scale`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L20)

<a id="rule-03c970462f8e5"></a> `::fused_rmsnorm_with_scale`。warp 配置 `iwarp` 取 `threadIdx.x / kWarpSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L32)

<a id="rule-3f1003aecbd5c"></a> `::fused_rmsnorm_with_scale_async`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L146)

<a id="rule-9d0c1e6926cf7"></a> `::fused_rmsnorm_with_scale_async`。计数 `kWarpCount` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L145)

<a id="rule-1ea237a5832d2"></a> `::fused_rmsnorm_with_scale_async`。分支 `条件分支 (hidden_states == 5120)`。batch 维 `kBatchPerBlock` 取 `kWarpCount / kWarpPerBatch`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L155)

<a id="rule-490a95b32229f"></a> `::fused_rmsnorm_with_scale_async`。分支 `条件分支 (hidden_states == 5120)`。batch 维 `kWarpPerBatch` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L154)

<a id="rule-05253cdfdf089"></a> `::fused_rmsnorm_with_scale_async`。分支 `条件分支 (hidden_states == 5120)，前项的 else 分支，条件分支 (hidden_states == 4096)`。batch 维 `kBatchPerBlock` 取 `kWarpCount / kWarpPerBatch`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L177)

<a id="rule-eceb4e557c207"></a> `::fused_rmsnorm_with_scale_async`。分支 `条件分支 (hidden_states == 5120)，前项的 else 分支，条件分支 (hidden_states == 4096)`。batch 维 `kWarpPerBatch` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L176)

<a id="rule-0f7b57d87c328"></a> `::fused_rmsnorm_with_scale_async`。分支 `条件分支 (hidden_states == 5120)，前项的 else 分支，条件分支 (hidden_states == 4096)，前项的 else 分支，条件分支 (hidden_states == 320)`。batch 维 `kBatchPerBlock` 取 `kWarpCount / kWarpPerBatch`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L199)

<a id="rule-97e598461714f"></a> `::fused_rmsnorm_with_scale_async`。分支 `条件分支 (hidden_states == 5120)，前项的 else 分支，条件分支 (hidden_states == 4096)，前项的 else 分支，条件分支 (hidden_states == 320)`。batch 维 `kWarpPerBatch` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/fused_rmsnorm_with_scale.cu#L198)

<a id="rule-ed399f4d1ad95"></a> `::fused_sampler_temperature_async`。块配置 `n_blocks_per_row` 取 `pick_n_blocks_per_row(batch_size, n_max_per_row)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L500)

<a id="rule-2d1d2e34d029e"></a> `::fused_sampler_temperature_kernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L99)

<a id="rule-7562918cf11b7"></a> `::fused_sampler_temperature_kernel`。warp 配置 `iwarp` 取 `tid / kWarpSize`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L106)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
