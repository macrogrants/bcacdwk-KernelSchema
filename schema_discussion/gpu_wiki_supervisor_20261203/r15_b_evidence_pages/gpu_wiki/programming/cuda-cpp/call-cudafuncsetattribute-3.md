# cudaFuncSetAttribute · 调用时的参数与作用域（3）

为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-806fab4a0f7d30"></a> `PipelineTest`：kernel为 `pipeline_async_basic_device<decltype(cluster_shape)`，属性为 `Stages>`，值为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_size`。 [pipeline_async.cu 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L172)

<a id="args-88db1fde78e3fc"></a> `PipelineTest`：kernel为 `pipeline_device< decltype(cluster_shape)`，属性为 `Stages>`，值为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_size`。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L218)

<a id="args-fa675af14eeee8"></a> `PipelineTest`：kernel为 `pipeline_device<decltype(cluster_shape)`，属性为 `Stages>`，值为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_size`。 [pipeline_tma_async.cu 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L228)

<a id="args-2f24748100c557"></a> `QuantTypeStaticVals`：kernel为 `generalLayerNorm<T`，属性为 `Tw`，值为 `QuantT`，`true`，`USE_DIFF_OF_SQUARES>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shmem_size`。 [norm.cuh 第 901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L901)

<a id="args-5430bd70e0fc78"></a> `Rank2K`：kernel为 `Kernel<Rank2Kkernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [rank_2k.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_2k.h#L280)

<a id="args-44f881064eb49a"></a> `RankK`：kernel为 `Kernel<RankKkernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [rank_k.h 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_k.h#L257)

<a id="args-91429d9b5aee97"></a> `RenormTempStorage`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [sampling.cuh 第 1850 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/sampling.cuh#L1850)

<a id="args-84682038c23c33"></a> `Result`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `dynamic_smem_bytes`。 [gpu_pipe_microbench.cu 第 422 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L422)

<a id="args-c1bbc662a1406d"></a> `Result`：kernel为 `kernel`，属性为 `cudaFuncAttributePreferredSharedMemoryCarveout`，值为 `cudaSharedmemCarveoutMaxShared`。 [gpu_pipe_microbench.cu 第 419 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L419)

<a id="args-76200c5d5e6956"></a> `SSD`：kernel为 `device_kernel<Kernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [ssd.hpp 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/device/ssd.hpp#L116)

<a id="args-f2a7375ada877b"></a> `Scale`：kernel为 `&fmha_mla_reference_kernel<ProblemShape`，属性为 `TensorSeq`，值为 `TensorPageTable`，`TensorQL`，`TensorQR`，`TensorCL`，`TensorKR`，`TensorO`，`TensorLSE`，`Scale>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`shared_mem`。 [fmha_mla_reference.hpp 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_mla_reference.hpp#L183)

<a id="args-3e4688d65ec196"></a> `ScatterLaunchPolicy`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `shm_size`。 [group_gemm_fp8_scatter.cu 第 362 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L362)

<a id="args-f897511eb4cc04"></a> `SharedStorageHorizontal`：kernel为 `scan_func`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [kernel_selective_state_update_stp.cuh 第 1296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1296)

<a id="args-43f8fb652e393d"></a> `SortTopKByIndexBlockRadixSort`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [topk.cuh 第 3147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L3147)

<a id="args-5e7d7ee064135f"></a> `SparseGemmWithAbsmax`：kernel为 `Kernel<GemmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [gemm_sparse_with_absmax.h 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L285)

<a id="args-c33c88c9378445"></a> `SparseTestbed`：kernel为 `test::gemm::threadblock::kernel_multistage_mma_sparse<Mma>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [mma_multistage_sparse_testbed.h 第 360 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L360)

<a id="args-0e6e93889f2a34"></a> `SparseTestbed`：kernel为 `test::gemm::threadblock::kernel_multistage_mma_sparse<Mma>`，属性为 `cudaFuncAttributePreferredSharedMemoryCarveout`，值为 `100`。 [mma_multistage_sparse_testbed.h 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L368)

<a id="args-7e53db65b87fb8"></a> `Symm`：kernel为 `Kernel<SymmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [symm.h 第 331 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L331)

<a id="args-fb8b9f57e14b3f"></a> `Testbed`：kernel为 `test::gemm::threadblock::kernel_multistage_mma<Mma>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [mma_multistage_testbed.h 第 299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L299)

<a id="args-a044ee6140188f"></a> `Testbed`：kernel为 `test::gemm::threadblock::kernel_multistage_mma<Mma>`，属性为 `cudaFuncAttributePreferredSharedMemoryCarveout`，值为 `100`。 [mma_multistage_testbed.h 第 310 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L310)

<a id="args-e9954cbef49d2b"></a> `TestbedAttention`：kernel为 `kernel_fn`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_bytes`。 [fused_multihead_attention_fixed_seqlen.cu 第 880 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L880)

<a id="args-7e40456baa8e5c"></a> `TmaAtomA`：kernel为 `*kernel_instance`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smemBytes`。 [tgv_gemm.cuh 第 1276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L1276)

<a id="args-436d67e318390c"></a> `TopkResults`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `MAX_SMEM_CARVEOUT`。 [fast_topk_clusters_exact.cuh 第 557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L557)

<a id="args-3d5ecafe0d974f"></a> `TopkResults`：kernel为 `kernel`，属性为 `cudaFuncAttributePreferredSharedMemoryCarveout`，值为 `100`。 [fast_topk_clusters_exact.cuh 第 558 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L558)

<a id="args-ec421120b5f374"></a> `TransformUniversalAdapter`：kernel为 `device_kernel<TransformKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [transform_universal_adapter.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/device/transform_universal_adapter.hpp#L145)

<a id="args-2e82cd6ddefbd9"></a> `Trmm`：kernel为 `Kernel<TrmmKernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [trmm.h 第 489 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L489)

<a id="args-cf7f78a1c5ce2d"></a> `TypeQKV`：kernel为 `*kernel_instance`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smemBytes`。 [tgv_gqa.cuh 第 2106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2106)

<a id="args-36f3146c1417cf"></a> `TypeQKV`：kernel为 `*kernel_instance`，属性为 `cudaFuncAttributeNonPortableClusterSizeAllowed`，值为 `1`。 [tgv_gqa.cuh 第 2108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2108)

<a id="args-e1459b37d985b2"></a> `Universal`：kernel为 `device_kernel<Kernel>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [device_universal.hpp 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/device_universal.hpp#L121)

<a id="args-e7e15481260660"></a> `Warpgroup1`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [phase1.cuh 第 626 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L626)

<a id="args-b1b29995d5ce57"></a> `__align__`：kernel为 `hgemm_wgmma_stages_tn<64`，属性为 `128`，值为 `16`，`BM`，`BN`，`BK`，`NUM_THREADS`，`K_STAGE`，`false>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_bytes`。 [notes-v2.cu 第 3591 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3591)

<a id="args-403bfdb19132b5"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_kernel<                 \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2189 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2189)

<a id="args-48a0835c7e9f21"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_kernel<                 \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2168 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2168)

<a id="args-f2909f2603521e"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_tn_kernel<              \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn.cu 第 539 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L539)

<a id="args-2251e25a99b199"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_tn_kernel<              \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn.cu 第 518 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L518)

<a id="args-348cf57160229c"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_tn_swizzle_kernel<      \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle.cu 第 618 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L618)

<a id="args-875ddd711db6b8"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_tn_swizzle_kernel<      \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle.cu 第 596 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L596)

<a id="args-2f442b6675a4a1"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_kernel<               \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2313 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2313)

<a id="args-47cfb227078017"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_kernel<               \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2290 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2290)

<a id="args-5155112727d272"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_rr_kernel<            \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2577 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2577)

<a id="args-38de22e59013ce"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_rr_kernel<            \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2554 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2554)

<a id="args-e6c3727e04fa24"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_swizzle_kernel<       \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_swizzle.cu 第 790 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L790)

<a id="args-ddcd52b6684985"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_swizzle_kernel<       \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_swizzle.cu 第 766 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L766)

<a id="args-63196ec503193c"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_tn_swizzle_x2_kernel< \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle_x2.cu 第 780 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L780)

<a id="args-38ae63da3b4a9c"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_tn_swizzle_x4_kernel< \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`false`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle_x4.cu 第 875 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L875)

<a id="args-ce3df2aa1e07fc"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_tn_swizzle_x4_kernel< \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle_x4.cu 第 851 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L851)

<a id="args-3eeb5d91dea3df"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_x4_kernel<            \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2446 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2446)

<a id="args-30fccae863b832"></a> `alternate(ifndef NO_MMA_HGEMM_BIN) else`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_x4_kernel<            \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 2423 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L2423)

<a id="args-a080ba7feb2873"></a> `alternate(ifndef NO_WGMMA_HGEMM_BIN) else`：kernel为 `\ hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn_kernel<                 \ WGMMA_M`，属性为 `WGMMA_N`，值为 `WGMMA_K`，`BM`，`BN`，`BK`，`NUM_THREADS`，`\ (stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_max_size`。 [hgemm_wgmma_fp16acc_stages_tn.cu 第 447 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L447)

<a id="args-69a94cf6e1c5b6"></a> `alternate(ifndef NO_WGMMA_HGEMM_BIN) else`：kernel为 `\ hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn_kernel<                 \ WGMMA_M`，属性为 `WGMMA_N`，值为 `WGMMA_K`，`BM`，`BN`，`BK`，`NUM_THREADS`，`\ (stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_max_size`。 [hgemm_wgmma_fp16acc_stages_tn.cu 第 427 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L427)

<a id="args-ff5757f7cedefe"></a> `alternate(ifndef NO_WGMMA_HGEMM_BIN) else`：kernel为 `\ hgemm_wgmma_m64n128k16_stages_tma_ws_tn_kernel<                        \ WGMMA_M`，属性为 `WGMMA_N`，值为 `WGMMA_K`，`BM`，`BN`，`BK`，`NUM_THREADS`，`\ (stages)`，`false>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_max_size`。 [hgemm_wgmma_fp32acc_stages_tn.cu 第 467 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L467)

<a id="args-7b382ccca32ed3"></a> `alternate(ifndef NO_WGMMA_HGEMM_BIN) else`：kernel为 `\ hgemm_wgmma_m64n128k16_stages_tma_ws_tn_kernel<                        \ WGMMA_M`，属性为 `WGMMA_N`，值为 `WGMMA_K`，`BM`，`BN`，`BK`，`NUM_THREADS`，`\ (stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_max_size`。 [hgemm_wgmma_fp32acc_stages_tn.cu 第 447 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L447)

<a id="args-cf918b5aa5ac11"></a> `hash_cache_key`：kernel为 `helixAllToAllKernel<ALLOW_VARIABLE_FIELD1>`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `totalDynamicShmemSize`。 [helixAllToAll.cu 第 514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L514)

<a id="args-89d42c9651bce5"></a> `hybrid_ep`：kernel为 `combine_kernel_ptr`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `SMEM_SIZE`。 [hybrid_ep.cuh 第 4602 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4602)

<a id="args-6aaad1c61ecdf2"></a> `hybrid_ep`：kernel为 `dispatch_kernel_ptr`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `SMEM_SIZE`。 [hybrid_ep.cuh 第 4491 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4491)

<a id="args-4cb12657cbfb59"></a> `if CUDART_VERSION >= 12080 and defined(DG_JIT_USE_RUNTIME_API)`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [handle.hpp 第 79 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/handle.hpp#L79)

<a id="args-14f6344130cb00"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [prefill_sm90.cuh 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L299)

<a id="args-c2bec432f2dfb2"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [prefill_sm90.cuh 第 338 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L338)

<a id="args-8834244587da86"></a> `ifndef FLASHINFER_BATCH_POD_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [batch_pod.cuh 第 338 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L338)

<a id="args-50734e06272787"></a> `ifndef FLASHINFER_CASCADE_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [cascade.cuh 第 656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L656)

<a id="args-b4c962dcd6e00e"></a> `ifndef FLASHINFER_DECODE_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [decode.cuh 第 689 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L689)

<a id="args-212ca13559c141"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [decode_mla_cute_sm80.cuh 第 528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L528)

<a id="args-efd838883106be"></a> `ifndef FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_`：kernel为 `func`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [invoke_selective_state_update_mtp.cuh 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L291)

<a id="args-8f6654a0f3e017"></a> `ifndef FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_ & ifdef FLASHINFER_MAMBA_ENABLE_SM100`：kernel为 `func`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [invoke_selective_state_update_mtp.cuh 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L160)

<a id="args-f96d7dd82775bb"></a> `ifndef FLASHINFER_MAMBA_LAUNCH_CHECKPOINTING_SSU_CUH_`：kernel为 `func`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [launch_checkpointing_ssu.cuh 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/launch_checkpointing_ssu.cuh#L96)

[返回cudaFuncSetAttribute 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
