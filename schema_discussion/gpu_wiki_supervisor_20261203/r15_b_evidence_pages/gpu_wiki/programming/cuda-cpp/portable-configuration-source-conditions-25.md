# PORTABLE · 内核配置如何取值（25）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e645a0681c254"></a> `::TestAllEVT`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1695)

<a id="rule-434a24e46852e"></a> `::TestAllEVT`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1703)

<a id="rule-44e1ee0b734dd"></a> `::TestAllEVT`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1695)

<a id="rule-e7131ec9b66dd"></a> `::TestAllTensorBroadcast`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L457)

<a id="rule-71bfc6aef3656"></a> `::TestAllTensorBroadcast`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L457)

<a id="rule-6799fe30bfd78"></a> `::TestAllTensorBroadcast`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L456)

<a id="rule-fe2023962dfb3"></a> `::TestAllTensorBroadcast`。流水级数 `Stages` 取 `Gemm::GemmKernel::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L456)

<a id="rule-a318d530f8e5f"></a> `::TestDriver`。尺寸 `tile_size` 取 `BlockThreads * ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_block_radix_rank.cu#L140)

<a id="rule-60f38f831f27d"></a> `::TestRuntimeDataTypeSmall`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3242)

<a id="rule-0cde80a0d4ac0"></a> `::TestRuntimeDataTypeSmall`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3242)

<a id="rule-46fd35229db0c"></a> `::TestRuntimeDataTypeSmall`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3240)

<a id="rule-aba7cdbb8ace1"></a> `::TestRuntimeDataTypeSmall`。几何形状 `TileShapeK` 取 `cute::size<2>(typename Gemm::GemmKernel::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2729)

<a id="rule-05125c942450d"></a> `::TestRuntimeDataTypeSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3247)

<a id="rule-909061bf115fc"></a> `::TestRuntimeDataTypeSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3247)

<a id="rule-739cba7ca2ca1"></a> `::TestRuntimeDataTypeSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3245)

<a id="rule-fd782a099fc23"></a> `::TestRuntimeDataTypeSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2734)

<a id="rule-6ef66dbd465b0"></a> `::TestShuffleKeyPositionBase`。数量 `num_samples` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L265)

<a id="rule-e9715f635b612"></a> `::TestSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3704)

<a id="rule-82a066fde5cd7"></a> `::TestSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3704)

<a id="rule-932e6a4cf1ecb"></a> `::TestSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3702)

<a id="rule-31b9594f7f98e"></a> `::TestSmall`。调度 `UsesStreamKScheduler` 取 `cute::is_same_v<typename Gemm::GemmKernel::TileSchedulerTag, cutlass::gemm::StreamKScheduler>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L3179)

<a id="rule-a5642128ec696"></a> `::TestSmall`。分支 `条件分支 (apply_alignment_offset)`。缩放项 `IsBlockScaleSupported` 取 `Gemm::EpilogueOutputOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2290)

<a id="rule-b167a0a264fc8"></a> `::TestSmall`。分支 `条件分支 (apply_alignment_offset)`。缩放项 `IsBlockScaleSupported` 取 `Gemm::EpilogueOutputOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2213)

<a id="rule-341edd63173ea"></a> `::TestSmall`。分支 `条件分支 (apply_alignment_offset)`。缩放项 `IsBlockScaleSupported` 取 `Gemm::EpilogueOutputOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2292)

<a id="rule-afa17eeff8035"></a> `::TestSmall`。分支 `条件分支 (apply_alignment_offset)`。缩放项 `IsBlockScaleSupported` 取 `Gemm::EpilogueOutputOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2292)

<a id="rule-29cd2c9678104"></a> `::ThreadLoadVolatilePointer`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `VOLATILE_MULTIPLE` 取 `sizeof(T) / sizeof(VolatileWord)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_load.cuh#L292)

<a id="rule-901e135aab2c2"></a> `::ThreadStoreVolatilePtr`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `VOLATILE_MULTIPLE` 取 `sizeof(T) / sizeof(VolatileWord)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_store.cuh#L268)

<a id="rule-f311d6e83b052"></a> `::TwoStageHolisticPlan`。分支 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_`。数据类型 `sizeof_dtype_o` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L1359)

<a id="rule-b83bc6e0a6a3b"></a> `::VariableLengthAttentionSum`。分支 `编译分支 FLASHINFER_CASCADE_CUH_`。流水级数 `num_smem_stages` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L754)

<a id="rule-183e1bc462de8"></a> `::VariableLengthAttentionSum`。分支 `编译分支 FLASHINFER_CASCADE_CUH_`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L752)

<a id="rule-fc62c7fba9fc7"></a> `::VariableLengthMergeStates`。分支 `编译分支 FLASHINFER_CASCADE_CUH_`。流水级数 `num_smem_stages` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L702)

<a id="rule-3deed690d1cbd"></a> `::VariableLengthMergeStates`。分支 `编译分支 FLASHINFER_CASCADE_CUH_`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L700)

<a id="rule-7b0965901b068"></a> `::_CCCL_DEVICE warp_shuffle_result<_Tp> warp_shuffle_up`。分支 `编译分支 _CUDA___WARP_WARP_SHUFFLE_H，编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 600`。warp 大小 `__warp_size` 取 `32u`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L105)

<a id="rule-cad22cbf40f27"></a> `::_CCCL_DEVICE warp_shuffle_result<_Up> warp_shuffle_down`。分支 `编译分支 _CUDA___WARP_WARP_SHUFFLE_H，编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 600`。warp 大小 `__warp_size` 取 `32u`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L153)

<a id="rule-49ab63099b0b6"></a> `::_CCCL_DEVICE warp_shuffle_result<_Up> warp_shuffle_idx`。分支 `编译分支 _CUDA___WARP_WARP_SHUFFLE_H，编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 600`。warp 大小 `__warp_size` 取 `32u`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L62)

<a id="rule-199b3b07340c7"></a> `::_CCCL_DEVICE warp_shuffle_result<_Up> warp_shuffle_xor`。分支 `编译分支 _CUDA___WARP_WARP_SHUFFLE_H，编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 600`。warp 大小 `__warp_size` 取 `32u`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_shuffle.h#L201)

<a id="rule-c7fb381c84664"></a> `::__device_start`。分支 `编译分支 __CUDAX_EXECUTION_STREAM_ADAPTOR`。线程数 `__block_threads` 取 `gpu_thread.count(block, __launch_config)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/stream/adaptor.cuh#L300)

<a id="rule-355b72161858b"></a> `::__device_start`。分支 `编译分支 __CUDAX_EXECUTION_STREAM_SCHEDULER`。线程数 `__block_threads` 取 `cuda::gpu_thread.count(cuda::block, __config)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/stream/scheduler.cuh#L156)

<a id="rule-bf9559b2c47eb"></a> `::__get_launch_config`。分支 `编译分支 __CUDAX_EXECUTION_BULK`。块配置 `__grid_blocks` 取 `::cuda::ceil_div(static_cast<int>(__shape), __block_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/bulk.cuh#L75)

<a id="rule-7570bdcf65e46"></a> `::__get_launch_config`。分支 `编译分支 __CUDAX_EXECUTION_BULK`。线程数 `__block_threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/bulk.cuh#L74)

<a id="rule-e0ab43c2a7e8c"></a> `::__host_start`。分支 `编译分支 __CUDAX_EXECUTION_STREAM_ADAPTOR`。线程数 `__block_threads` 取 `gpu_thread.count(block, __launch_config)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/stream/adaptor.cuh#L272)

<a id="rule-aaeaa8af4a224"></a> `::__launch_bounds__`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3992)

<a id="rule-d05fe2fb7ff79"></a> `::__launch_bounds__`。warp 数 `NUM_OF_WARPS_PER_BLOCK` 取 `NUM_THREADS_PER_BLOCK / WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3993)

<a id="rule-d5d3a42c2178a"></a> `::__launch_bounds__`。warp 配置 `num_of_tokens_per_warp` 取 `num_of_tokens_per_thread * WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4002)

<a id="rule-e8b9311516e6b"></a> `::__launch_bounds__`。块配置 `num_of_tokens_per_block` 取 `num_of_tokens_per_warp * NUM_OF_WARPS_PER_BLOCK`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4003)

<a id="rule-acba11f45ebdd"></a> `::__launch_bounds__`。流水模式 `STAGES_PER_PIPELINE` 取 `NUM_OF_STAGES / NUM_PIPELINES`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3634)

<a id="rule-2f86fe48bbeb7"></a> `::__launch_bounds__`。线程布局 `num_of_tokens_per_thread` 取 `((num_of_total_attn_tokens - 1) / NUM_OF_TOTAL_THREADS) + 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4001)

<a id="rule-da9b3748be1ff"></a> `::__launch_bounds__`。线程数 `NUM_OF_TOTAL_THREADS` 取 `NUM_THREADS_PER_BLOCK * NUM_OF_BLOCKS`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3996)

<a id="rule-7906116b657ae"></a> `::__launch_bounds__`。分支 `条件分支 (NUM_LSA_TEAMS != 1)`。线程布局 `num_of_token_rows_per_thread` 取 `((num_of_total_token_rows - 1) / NUM_OF_TOTAL_THREADS) + 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4319)

<a id="rule-431fceda54ae8"></a> `::__launch_bounds__`。分支 `编译分支 HYBRIDEP_ENABLE_WARP_TIMING，条件分支 (threadIdx.x % 32 == 0)`。warp 数 `_WT_WARPS` 取 `(INTER_NODE_GROUP::size() + INTRA_NODE_G2S_GROUP::size() + INTRA_NODE_S2G_GROUP::size()) / 32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3705)

<a id="rule-e8fb9e0c2b224"></a> `::__launch_impl`。分支 `编译分支 _CUDAX__LAUNCH_LAUNCH`。cluster 配置 `__has_cluster_level` 取 `_Hierarchy::has_level(cluster)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__launch/launch.cuh#L113)

<a id="rule-e453cea5e2262"></a> `::__opstate_t`。分支 `编译分支 __CUDAX_EXECUTION_STREAM_SCHEDULER`。线程数 `__block_threads` 取 `cuda::gpu_thread.count(cuda::block, __config)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/stream/scheduler.cuh#L137)

<a id="rule-3f7c368fd604a"></a> `::accumApplyLSEToSmem`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1781)

<a id="rule-1d0344341d70a"></a> `::accumApplyLSEToSmem`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1920)

<a id="rule-5c1980877177b"></a> `::accumApplyLSEToSmem`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1781)

<a id="rule-39ff874a165d3"></a> `::accumApplyLSEToSmem`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1920)

<a id="rule-ea6d27a60d317"></a> `::accumApplyLSEToSmem`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1781)

<a id="rule-11be2f88b1f2f"></a> `::accumApplyLSEToSmem`。warp 数 `WarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1920)

<a id="rule-741af8bf9fc87"></a> `::act_mul_and_quant_async`。分支 `条件分支 (intermediate_size >= 1024)，前项的 else 分支`。块配置 `kNumWarpPerBlock` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L566)

<a id="rule-bda11d5e7dfd9"></a> `::act_mul_and_quant_async`。分支 `条件分支 (intermediate_size >= 1024)，前项的 else 分支，条件分支 (intermediate_size <= 256)`。warp 配置 `kRowPerWarp` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L568)

<a id="rule-926d9efeb4c5e"></a> `::act_mul_and_quant_async`。分支 `条件分支 (intermediate_size >= 1024)，前项的 else 分支，条件分支 (intermediate_size <= 256)`。块配置 `kRowPerBlock` 取 `kNumWarpPerBlock * kRowPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L569)

<a id="rule-0c60df5fc0dfd"></a> `::act_mul_and_quant_async`。分支 `条件分支 (intermediate_size >= 1024)，前项的 else 分支，条件分支 (intermediate_size <= 256)，前项的 else 分支`。warp 配置 `kRowPerWarp` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L596)

<a id="rule-5d08450e6e16c"></a> `::act_mul_and_quant_async`。分支 `条件分支 (intermediate_size >= 1024)，前项的 else 分支，条件分支 (intermediate_size <= 256)，前项的 else 分支`。块配置 `kRowPerBlock` 取 `kNumWarpPerBlock * kRowPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/activation.cu#L597)

<a id="rule-adb0f19f6aabe"></a> `::add_init_out`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1482)

<a id="rule-e0eeb6b85af68"></a> `::add_init_out`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `K_TILE` 取 `cute::tile_size<2>(TiledMma{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1483)

<a id="rule-82e40ad1ae854"></a> `::add_init_out`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `NUM_K_TILES` 取 `DSTATE / K_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1484)

<a id="rule-eaecc8992e159"></a> `::add_init_out_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `SmemT::NPREDICTED_PAD_MMA_M`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L953)

<a id="rule-998ff372830cf"></a> `::add_init_out_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。tile 配置 `K_TILE` 取 `MMA_prop::K_BIG`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L954)

<a id="rule-7eae1e8f042ef"></a> `::add_init_out_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。tile 配置 `NUM_K_TILES` 取 `DSTATE / K_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L955)

<a id="rule-86426d964ba1c"></a> `::add_init_out_8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。tile 配置 `N_TILE` 取 `cute::tile_size<1>(TiledMma{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L956)

<a id="rule-878c9669aba04"></a> `::adjacent_inversion_test`。数量 `num_samples` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/uniformity.pass.cpp#L325)

<a id="rule-bffa674de63eb"></a> `::are_tile_shapes_supported_sm100`。tile 配置 `TileM` 取 `size<0>(CtaShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L241)

<a id="rule-438ae44deaefc"></a> `::are_tile_shapes_supported_sm100`。tile 配置 `TileN` 取 `size<1>(CtaShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L242)

<a id="rule-9c4300f971936"></a> `::are_tile_shapes_supported_sm120`。tile 配置 `TileK` 取 `size<2>(CtaShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L307)

<a id="rule-ac1975e4f328b"></a> `::are_tile_shapes_supported_sm120`。tile 配置 `TileM` 取 `size<0>(CtaShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L305)

<a id="rule-9f8b333d40486"></a> `::are_tile_shapes_supported_sm120`。tile 配置 `TileN` 取 `size<1>(CtaShape{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L306)

<a id="rule-179bd09c0e747"></a> `::assign_attention_decode_task_async`。tile 配置 `kTileN` 取 `decltype(tilen_tag)::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/assign_task.cu#L311)

<a id="rule-74590033be63c"></a> `::assign_attention_decode_task_kernel`。步幅 `kTaskStride` 取 `dynamic::kTaskScheduleInfoStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/assign_task.cu#L137)

<a id="rule-4a8acc56d6ba1"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `input_batch_stride` 取 `max_splitk * input_chunk_stride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L48)

<a id="rule-f09e624558af9"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `input_chunk_stride` 取 `num_seq_q * input_seq_stride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L47)

<a id="rule-ee9cf39279ce9"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `input_seq_stride` 取 `num_head_q * num_dim_v`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L46)

<a id="rule-462e6a9e5d012"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `kTaskStride` 取 `dynamic::kTaskScheduleInfoStride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L38)

<a id="rule-6bd05e5afb69b"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `lse_batch_stride` 取 `max_splitk * lse_chunk_stride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L44)

<a id="rule-f95d817c46f70"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `lse_chunk_stride` 取 `num_head_k * lse_kv_head_stride`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L43)

<a id="rule-5f05470043a4e"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。步幅 `lse_kv_head_stride` 取 `num_seq_q * pad_heads_per_group`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L42)

<a id="rule-346c7523ef438"></a> `::attention_decode_dynamic_splitk_combine_kernel`。分支 `编译分支 SRC_ATTENTION_DECODE_SPLITK_COMBINE_KERNELS_CUH_`。线程布局 `kItemsPerThread` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/splitk_combine_kernels.cuh#L27)

<a id="rule-2ad0ea3d49bef"></a> `::attention_prefill_bf16_async`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/prefill.cc#L26)

<a id="rule-ac5c2cfaef12e"></a> `::attention_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3143)

<a id="rule-f56e8741c92df"></a> `::attention_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3141)

<a id="rule-e9bc333ff6883"></a> `::attention_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3142)

<a id="rule-ae0185004363b"></a> `::attention_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3144)

<a id="rule-abacf26810667"></a> `::attention_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L236)

<a id="rule-9967a84b21e35"></a> `::attention_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L234)

<a id="rule-2571d133f9a9b"></a> `::attention_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileN` 取 `Config::kTileN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L235)

<a id="rule-f7d322d1d36b0"></a> `::attention_prefill_bf16_warp_specialization_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileV` 取 `Config::kTileV`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L237)

<a id="rule-d98e5b80f6627"></a> `::attention_with_kvcache_blocksparse_prefill_fp8_entry`。tile 配置 `kTileM` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L312)

<a id="rule-a27a69e36461e"></a> `::attention_with_kvcache_blocksparse_prefill_fp8_entry`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L313)

<a id="rule-b0f2f6b528580"></a> `::attention_with_kvcache_prefill_bf16_async`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/prefill.cc#L52)

<a id="rule-b4648f42cd43d"></a> `::attention_with_kvcache_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileK` 取 `Config::kTileK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3443)

<a id="rule-705a6efc81a6b"></a> `::attention_with_kvcache_prefill_bf16_multi_stage_kernel`。分支 `编译分支 SRC_ATTENTION_PREFILL_KERNELS_CUH_`。tile 配置 `kTileM` 取 `Config::kTileM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L3441)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
