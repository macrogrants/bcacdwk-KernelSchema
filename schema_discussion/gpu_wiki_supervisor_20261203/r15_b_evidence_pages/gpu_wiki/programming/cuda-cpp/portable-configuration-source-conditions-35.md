# PORTABLE · 内核配置如何取值（35）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a42b87bedf246"></a> `::padDstate`。对齐要求 `alignment` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L58)

<a id="rule-abc3dafe3f7a7"></a> `::padDstate`。对齐要求 `alignment` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L59)

<a id="rule-e2d877a975249"></a> `::pad_to_multiple_of_16`。对齐要求 `ALIGNMENT` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L91)

<a id="rule-50c80acaedc86"></a> `::page_produce_kv`。MMA 组织 `NUM_MMA_D` 取 `produce_v ? KTraits::NUM_MMA_D_VO : KTraits::NUM_MMA_D_QK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L434)

<a id="rule-114dd33c8fab8"></a> `::page_produce_kv`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L433)

<a id="rule-41280c5cc5149"></a> `::page_produce_kv`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L432)

<a id="rule-b2043d985de2f"></a> `::page_produce_kv`。warp 数 `NUM_WARPS` 取 `KTraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L431)

<a id="rule-ebb95fe363c22"></a> `::page_produce_kv_sf`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L528)

<a id="rule-e320a236faaf4"></a> `::page_produce_kv_sf`。warp 数 `NUM_WARPS` 取 `KTraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L527)

<a id="rule-2bb5d684b31a9"></a> `::page_produce_kv_sf`。线程数 `THREADS_PER_CTA` 取 `NUM_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L534)

<a id="rule-7332ea365f222"></a> `::pipelined_kloop_gemm`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `K_TILE` 取 `cute::tile_size<2>(TiledMma{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1369)

<a id="rule-eaf1138f633b8"></a> `::pipelined_kloop_gemm`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `N_TILE` 取 `cute::tile_size<1>(TiledMma{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1368)

<a id="rule-70bd41eeb4422"></a> `::pod_with_kv_cache_tensor`。tile 配置 `CTA_TILE_Q` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/pod.cu#L267)

<a id="rule-2d2f2c088f000"></a> `::pooling_nhwc`。步幅 `stride_H` 取 `stride.row()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L372)

<a id="rule-d5edb91d04e06"></a> `::pooling_nhwc`。步幅 `stride_H` 取 `stride.row()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L372)

<a id="rule-67fff9f606e16"></a> `::pooling_nhwc`。步幅 `stride_W` 取 `stride.column()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L373)

<a id="rule-54ce30836052d"></a> `::pooling_nhwc`。步幅 `stride_W` 取 `stride.column()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L373)

<a id="rule-e0fc0a5d34e3b"></a> `::pooling_nhwc_element1_kernel`。尺寸 `kernel_size2` 取 `kernel_H * kernel_W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L113)

<a id="rule-1ad592c729167"></a> `::pooling_nhwc_element1_kernel`。尺寸 `kernel_size2` 取 `kernel_H * kernel_W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L113)

<a id="rule-ad9029676d4c1"></a> `::pooling_nhwc_element2_kernel`。尺寸 `kernel_size2` 取 `kernel_H * kernel_W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L179)

<a id="rule-a50c8d6a087d9"></a> `::pooling_nhwc_element2_kernel`。尺寸 `kernel_size2` 取 `kernel_H * kernel_W`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L179)

<a id="rule-087ecf8a7440c"></a> `::populateRandomBufferKernel`。线程布局 `elem_per_thread` 取 `128 / sizeof(uint4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L4247)

<a id="rule-a5b58b9d3e10f"></a> `::prefetch_offest`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L52)

<a id="rule-f7fdde30dc208"></a> `::prefetch_offest`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_KV` 取 `KTraits::NUM_WARPS_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L51)

<a id="rule-0d0c7b7cb73dd"></a> `::prefetch_offest`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L50)

<a id="rule-be9178189c4c9"></a> `::prefetch_offest`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。坐标布局 `KV_THR_LAYOUT_COL` 取 `KTraits::KV_THR_LAYOUT_COL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L49)

<a id="rule-0143ee140f9dd"></a> `::prefetch_offest`。分支 `编译分支 FLASHINFER_PERSISTENT_CUH_`。坐标布局 `KV_THR_LAYOUT_ROW` 取 `KTraits::KV_THR_LAYOUT_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L48)

<a id="rule-43ea54fcee844"></a> `::prefetch_tile`。分支 `条件分支 (THRUST_NS_QUALIFIER::is_contiguous_iterator_v<It>)`。步幅 `prefetch_byte_stride` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L86)

<a id="rule-a207c200a7c56"></a> `::prefill`。tile 配置 `TILE_M_1` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L526)

<a id="rule-6b166708af318"></a> `::prefill`。tile 配置 `TILE_N_1` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L527)

<a id="rule-007fd9858fef8"></a> `::prefill`。线程数 `NUM_THREADS` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L529)

<a id="rule-a4466802ad93b"></a> `::produce_kv`。MMA 组织 `NUM_MMA_D` 取 `produce_v ? KTraits::NUM_MMA_D_VO : KTraits::NUM_MMA_D_QK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L364)

<a id="rule-02f3f72b1976f"></a> `::produce_kv`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L365)

<a id="rule-b640eb3113c76"></a> `::produce_kv`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L361)

<a id="rule-864ecfadddb15"></a> `::produce_kv`。warp 数 `NUM_WARPS_Q` 取 `KTraits::NUM_WARPS_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L363)

<a id="rule-4ee4fad362c9e"></a> `::produce_kv`。warp 数 `NUM_WARPS` 取 `KTraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L362)

<a id="rule-0203a934ab378"></a> `::produce_kv_sf`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L609)

<a id="rule-de2eed14ea17c"></a> `::produce_kv_sf`。warp 数 `NUM_WARPS` 取 `KTraits::NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L608)

<a id="rule-c8d938c1d5e92"></a> `::produce_kv_sf`。线程数 `THREADS_PER_CTA` 取 `NUM_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L615)

<a id="rule-ccb6a1a59c0da"></a> `::producer_func_horizontal`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `stagesBoth` 取 `DSTATE / colsPerStage - numStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L823)

<a id="rule-b2a7e584fc245"></a> `::producer_func_horizontal`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `stagesReadOnly` 取 `numStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L822)

<a id="rule-f08ba0d9ca438"></a> `::producer_func_horizontal`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `stagesWriteOnly` 取 `numStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L824)

<a id="rule-a34969960f5f1"></a> `::producer_func_vertical`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L334)

<a id="rule-ab65d87385ef4"></a> `::producer_func_vertical`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `stagesBoth` 取 `DIM / rowsPerStage - numStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L339)

<a id="rule-befe396c4b46e"></a> `::producer_func_vertical`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `stagesReadOnly` 取 `numStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L338)

<a id="rule-11224043f3922"></a> `::producer_func_vertical`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。流水级数 `stagesWriteOnly` 取 `numStages`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L340)

<a id="rule-2a9f4ce67af0b"></a> `::q_smem_inplace_apply_rotary`。分支 `条件分支 (get_warp_idx_kv<KTraits>(tid.z) == 0)`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L734)

<a id="rule-d0247154492ae"></a> `::q_smem_inplace_apply_rotary_with_pos`。分支 `条件分支 (get_warp_idx_kv<KTraits>(tid.z) == 0)`。步幅 `UPCAST_STRIDE_Q` 取 `KTraits::UPCAST_STRIDE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L770)

<a id="rule-cc9934e475f9b"></a> `::qkv_tma_setup_prefill`。tile 配置 `TILE_M_1` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L212)

<a id="rule-d52f1ba995f34"></a> `::qkv_tma_setup_prefill`。tile 配置 `TILE_N_1` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L213)

<a id="rule-9092814a573fb"></a> `::quantizePackedFPXValue`。线程数 `NumThreadsPerSF` 取 `VecSize / CVT_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1028)

<a id="rule-fc7202cc9ccdf"></a> `::quantize_store_fp8`。分支 `编译分支 FLASHINFER_FUSED_QK_RMSNORM_ROPE_CUH_`。线程布局 `numFloat2PerThread` 取 `numElemsPerThread / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L285)

<a id="rule-4cbed121c77ad"></a> `::query_mask_buffer`。线程数 `kNumThreads` 取 `1024`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L1087)

<a id="rule-57d399f2880bb"></a> `::rank`。块配置 `nblocks` 取 `launch_config[1]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L145)

<a id="rule-29e691399ab9b"></a> `::rank`。线程数 `nthreads` 取 `launch_config[2]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L146)

<a id="rule-47f671060ec11"></a> `::reduceCopy`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。尺寸 `scalarSize` 取 `sizeof(T)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L479)

<a id="rule-f511f1c464367"></a> `::reduceCopyLoop`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。warp 数 `warpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L367)

<a id="rule-7286cb31e6a9c"></a> `::reduceCopyLoop`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。步幅 `defaultStride` 取 `CoopStride<Coop>::value`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L368)

<a id="rule-b790944f3df9f"></a> `::reduceCopyLoop`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。步幅 `stride` 取 `(defaultStride != 0) ? defaultStride : min(coopSize, warpSize)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L369)

<a id="rule-f5d752aab6236"></a> `::reduceCopyLoopCoreImpl`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。warp 数 `warpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L40)

<a id="rule-f8fef7418c1ef"></a> `::reduceCopyLoopCoreImpl`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。步幅 `coopStride` 取 `CoopStride<Coop>::value`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L41)

<a id="rule-582e19dbdb6b1"></a> `::reduceCopyLoopCoreImpl`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。步幅 `runtimeStride` 取 `(coopStride != 0) ? coopStride : min(coopSize, warpSize)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L45)

<a id="rule-407e8f670fae9"></a> `::reduceCopyLoopCoreImpl`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。步幅 `stride` 取 `(coopStride != 0) ? coopStride : warpSize`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L42)

<a id="rule-ae33b3359f225"></a> `::reduceCopyLoopCoreImpl`。分支 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)`。线程布局 `threadRank` 取 `coop.thread_rank()`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L43)

<a id="rule-839db9ec9d51c"></a> `::reduce_async`。分支 `条件分支 (use_pdl)`。线程布局 `kThreadPerBlock` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/reduce.cu#L94)

<a id="rule-195b2fe9e1095"></a> `::reduce_async`。分支 `条件分支 (use_pdl)，前项的 else 分支`。线程布局 `kThreadPerBlock` 取 `256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/reduce.cu#L127)

<a id="rule-15af6fceefb03"></a> `::reduce_max`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L500)

<a id="rule-120d2fafa8e6f"></a> `::reduce_max`。warp 大小 `warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L518)

<a id="rule-927703ee9c3eb"></a> `::reformat_x_scale_async`。分支 `条件分支 (n == 16)`。warp 数 `kNumWarpsPerCTA` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L468)

<a id="rule-2936b7beeb1ee"></a> `::reformat_x_scale_async`。分支 `条件分支 (n == 16)`。线程布局 `kElementsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L469)

<a id="rule-bb7759557ed9f"></a> `::reformat_x_scale_async`。分支 `条件分支 (n == 16)，前项的 else 分支`。warp 数 `kNumWarpsPerCTA` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L484)

<a id="rule-be509c1c08aab"></a> `::reformat_x_scale_async`。分支 `条件分支 (n == 16)，前项的 else 分支`。线程布局 `kElementsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/group_gemm_blockwise_fp8.cu#L485)

<a id="rule-0f4034930a998"></a> `::reorder16bQHeadsToMatch8bKCache`。warp 数 `nbWorkingWarps` 取 `mha::min(nbWarps, nbWarpIters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L207)

<a id="rule-05719b5c449c4"></a> `::reorder16bQHeadsToMatch8bKCache`。warp 配置 `nbWarpIters` 取 `exactDiv(exactDiv(cols, 2) * rows, warp_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L206)

<a id="rule-41de36de052bf"></a> `::reorder_column`。几何形状 `InstructionShapeCol` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_reorder.h#L52)

<a id="rule-0b94a968deffe"></a> `::reorder_column`。几何形状 `InstructionShapeCol` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_reorder.h#L52)

<a id="rule-a90baa0948185"></a> `::reorder_column`。线程布局 `ElementsPerThread` 取 `InstructionShapeCol / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_reorder.h#L54)

<a id="rule-6fffb4f236c87"></a> `::reorder_column`。线程布局 `ElementsPerThread` 取 `InstructionShapeCol / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_reorder.h#L54)

<a id="rule-1cd98b7f41536"></a> `::reorder_tensor`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L488)

<a id="rule-543fafea793ff"></a> `::reorder_tensor`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L431)

<a id="rule-99fbcbfda0ff8"></a> `::reorder_tensor`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L439)

<a id="rule-6c977be761a12"></a> `::reorder_tensor`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L429)

<a id="rule-80e9489268e59"></a> `::reorder_tensor`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L429)

<a id="rule-dcb1eb5ac052f"></a> `::repack_fp8_tile_to_bf16`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L891)

<a id="rule-cfccb428b24e6"></a> `::repack_fp8_tile_to_bf16`。线程数 `NUM_THREADS` 取 `KTraits::NUM_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L890)

<a id="rule-5642f9da26bb6"></a> `::replay_state_mma`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L288)

<a id="rule-0d9435d517a58"></a> `::replay_state_mma_8bit_chain`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `SmemT::MAX_WINDOW_PAD_MMA_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L276)

<a id="rule-d465ec1e830c9"></a> `::replay_state_mma_8bit_chain`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L277)

<a id="rule-00eba49d39bdc"></a> `::replay_state_mma_8bit_chain`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。warp 数 `NUM_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L272)

<a id="rule-b9a55c843b3f5"></a> `::replay_state_mma_8bit_chain`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。warp 配置 `M_PER_WARP` 取 `D_PER_CTA / NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L273)

<a id="rule-155e25e37dd5a"></a> `::replay_state_mma_8bit_chain`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。线程布局 `D_ROWS_PER_THREAD` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L304)

<a id="rule-f4e2023410386"></a> `::role_epilogue`。线程布局 `elemsPerThread` 取 `DIM / warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L337)

<a id="rule-f4009a9404c96"></a> `::role_update_state`。warp 配置 `rowsPerWarpPerPass` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L193)

<a id="rule-d99d1ae552efc"></a> `::role_update_state`。warp 配置 `rowsPerWarp` 取 `DIM / NUM_COMPUTE_WARPS_PER_GROUP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L192)

<a id="rule-8409199ab70f0"></a> `::role_update_state`。线程布局 `stateValuesPerThread` 取 `DSTATE / warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_vertical.cuh#L197)

<a id="rule-cb76e6067c985"></a> `::role_update_state_horizontal`。tile 配置 `elemsPerTileMember` 取 `sramReadsPerThreadPerTile * stateValuesPerBank`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L183)

<a id="rule-10b9e3de53898"></a> `::role_update_state_horizontal`。tile 配置 `elemsPerTile` 取 `elemsPerTileMember * lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L184)

<a id="rule-d8750ac1a9a1b"></a> `::role_update_state_horizontal`。tile 配置 `numTiles` 取 `stateValuesPerThread / elemsPerTileMember`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L185)

<a id="rule-a875d6d516773"></a> `::role_update_state_horizontal`。tile 配置 `pairsPerTileMember` 取 `elemsPerTileMember / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L189)

<a id="rule-297612a26a143"></a> `::role_update_state_horizontal`。warp 配置 `rowsPerWarp` 取 `horiz::ROWS_PER_WARP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L169)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
