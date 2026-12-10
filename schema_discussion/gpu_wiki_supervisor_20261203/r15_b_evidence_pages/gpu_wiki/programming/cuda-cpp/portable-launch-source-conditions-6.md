# PORTABLE · 实际启动几何（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ad2596f608d5a"></a> `catch2_test_thread_reduce_partial`。启动 `thread_reduce_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_partial.cu#L286)

<a id="rule-ad20c462d00f4"></a> `catch2_test_thread_scan_exclusive_partial`。启动 `thread_scan_exclusive_partial_kernel_array`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L341)

<a id="rule-9a968e93a3cdd"></a> `catch2_test_thread_scan_exclusive_partial`。启动 `thread_scan_exclusive_partial_kernel_span`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L353)

<a id="rule-d3602ea93ece3"></a> `catch2_test_thread_scan_exclusive_partial`。启动 `thread_scan_exclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L186)

<a id="rule-14f50ed12002c"></a> `catch2_test_thread_scan_exclusive_partial`。启动 `thread_scan_exclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L243)

<a id="rule-ac4b6efde15ca"></a> `catch2_test_thread_scan_exclusive_partial`。启动 `thread_scan_exclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L408)

<a id="rule-7f5f58996b7ef"></a> `catch2_test_thread_scan_inclusive_partial`。启动 `thread_scan_inclusive_partial_kernel_array`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L341)

<a id="rule-fe145967198d8"></a> `catch2_test_thread_scan_inclusive_partial`。启动 `thread_scan_inclusive_partial_kernel_span`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L353)

<a id="rule-302f7b43f4045"></a> `catch2_test_thread_scan_inclusive_partial`。启动 `thread_scan_inclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L194)

<a id="rule-a201454ef5a35"></a> `catch2_test_thread_scan_inclusive_partial`。启动 `thread_scan_inclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L254)

<a id="rule-cd101cd5a0940"></a> `catch2_test_thread_scan_inclusive_partial`。启动 `thread_scan_inclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L408)

<a id="rule-4f02bf0e06a22"></a> `test_trans_0189`。启动 `transpose_and_interleave_row0189`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_trans_0189.cu#L73)

<a id="rule-c5363cf183d1a"></a> `for_each_canceled.pass`。启动 `vec_add1_deprecated`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `bpg, tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L215)

<a id="rule-06990fb50abdd"></a> `for_each_canceled.pass`。启动 `vec_add1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `bpg, tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L178)

<a id="rule-4d9477951912b"></a> `for_each_canceled.pass`。启动 `vec_add2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(bpgx, bpgy, 1), tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L191)

<a id="rule-2e8ac14dcac37"></a> `for_each_canceled.pass`。启动 `vec_add3`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(bpgx, bpgy, bpgz), tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L205)

<a id="rule-7a1cc31d5afc1"></a> `for_each_canceled.pass`。启动 `vec_add_det1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `bpg, tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L142)

<a id="rule-876adae01dd75"></a> `for_each_canceled.pass`。启动 `vec_add_det2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(bpgx, bpgy, 1), tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L155)

<a id="rule-7d461e487eb67"></a> `for_each_canceled.pass`。启动 `vec_add_det3`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(bpgx, bpgy, bpgz), tpb`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L169)

<a id="rule-de6871a50f53a"></a> `vectorAdd_cudastf`。启动 `vectorAdd`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocksPerGrid, threadsPerBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/0_Introduction/vectorAdd/vectorAdd_cudastf.cu#L112)

<a id="rule-c874c52328534"></a> `catch2_test_warp_scan`。启动 `warp_combine_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, LOGICAL_WARP_THREADS * TOTAL_WARPS`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L40)

<a id="rule-455783a208021"></a> `catch2_test_warp_scan_partial_helper`。启动 `warp_combine_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, LogicalWarpThreads * TotalWarps`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L48)

<a id="rule-608e21b3102fc"></a> `catch2_test_warp_scan`。启动 `warp_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, LOGICAL_WARP_THREADS * TOTAL_WARPS`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L75)

<a id="rule-5802e50dd4693"></a> `catch2_test_warp_scan_partial_helper`。启动 `warp_scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, LogicalWarpThreads * TotalWarps`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L85)

<a id="rule-bba07776e6958"></a> `pipeline_divergent_threads.pass`。启动 `with_staging`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, nthreads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_divergent_threads.pass.cpp#L131)

<a id="rule-37563b232bcc9"></a> `catch2_test_util_device`。启动 `write_ptx_version_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_util_device.cu#L33)

<a id="rule-9e1624490674f"></a> `test_backend`。启动 `zero_probe_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L123)

<a id="rule-93616d22aa314"></a> `::AirTopPRenormProb`。启动 `AirTopPRenormInitKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `batch_size, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L517)

<a id="rule-349e31d8f9ced"></a> `::DeviceSegmentedSortContinuation`。分支 `条件分支 (large_segments > 0)，编译分支 CUB_DEBUG_LOG`。启动 `DeviceSegmentedSortKernelLarge`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_sort.cuh#L85)

<a id="rule-f741c0f8134b8"></a> `::DeviceSegmentedSortContinuation`。分支 `条件分支 (small_and_medium_blocks_in_grid)，编译分支 CUB_DEBUG_LOG`。启动 `DeviceSegmentedSortKernelSmall`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_sort.cuh#L131)

<a id="rule-935eb2ef07933"></a> `::Functional_divides_f16xN`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L307)

<a id="rule-98b2212010d26"></a> `::Functional_divides_f16xN`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L307)

<a id="rule-c249944099536"></a> `::Functional_minus_f16xN`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L189)

<a id="rule-26d177259abb1"></a> `::Functional_minus_f16xN`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L189)

<a id="rule-2c759d48818d1"></a> `::Functional_multiplies_f16xN`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L247)

<a id="rule-434af2a64ba9b"></a> `::Functional_multiplies_f16xN`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L247)

<a id="rule-9c7dd03fbaa52"></a> `::Functional_multiply_add_QuaternionT`。启动 `test::core::kernel::trinary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(kM,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L469)

<a id="rule-1979478a9d3d3"></a> `::Functional_multiply_add_QuaternionT`。启动 `test::core::kernel::trinary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(kM,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L469)

<a id="rule-049c4c6b74ec4"></a> `::Functional_multiply_add_TxN`。启动 `test::core::kernel::trinary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L382)

<a id="rule-f7082497cc416"></a> `::Functional_multiply_add_TxN`。启动 `test::core::kernel::trinary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L382)

<a id="rule-225eb9d3ff6f4"></a> `::GemmProfilerBackend::prepareRouting`。分支 `条件分支 (mMinLatencyMode)，前项的 else 分支`。启动 `prepareFakeRouterBuffers`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dim, num_threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L4601)

<a id="rule-f4ba31ac40459"></a> `::InvokePasses`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `SegmentedDeviceReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%ld, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_reduce.cuh#L278)

<a id="rule-fdb7bde3bd608"></a> `::SeqChunkCumsumLauncher`。分支 `条件分支 (num_seqs + 1 <= 1024)`。启动 `SeqChunkCumsumKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L202)

<a id="rule-6c9037979ec06"></a> `::SeqChunkCumsumLauncher`。分支 `条件分支 (num_seqs + 1 <= 1024)，前项的 else 分支`。启动 `InitTileStateKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `init_blocks, init_threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L227)

<a id="rule-5959994d69ef2"></a> `::SeqChunkCumsumLauncher`。分支 `条件分支 (num_seqs + 1 <= 1024)，前项的 else 分支`。启动 `SeqChunkCumsumKernelMultiBlock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `n_tiles, TILE_SIZE, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L230)

<a id="rule-51807815ae1f1"></a> `bfloat16_t / device_conversion`。启动 `convert_and_pack_bf16`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L112)

<a id="rule-c1e34f3d88f51"></a> `bfloat16_t / device_conversion`。启动 `convert_and_pack_bf16`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L112)

<a id="rule-40360a3a71b13"></a> `bfloat16_t / device_conversion`。启动 `convert_bf16_f32`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L89)

<a id="rule-cc5f855f983b6"></a> `bfloat16_t / device_conversion`。启动 `convert_bf16_f32`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L89)

<a id="rule-a96f7933c9431"></a> `FUnction / maximum_half_device`。启动 `cutlass_test::test_cutlass_maximum`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L558)

<a id="rule-a1ef7c9837ce0"></a> `FUnction / maximum_half_device`。启动 `cutlass_test::test_cutlass_maximum`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L558)

<a id="rule-bd042a81bde0a"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L197)

<a id="rule-10b92e318f453"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L219)

<a id="rule-64de156b02832"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L241)

<a id="rule-ad7281bcf6da2"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L263)

<a id="rule-afc90d0796412"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L285)

<a id="rule-0b00b52d7a0a4"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L307)

<a id="rule-0fb5c6c63e6a4"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L329)

<a id="rule-87487a5527565"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L351)

<a id="rule-7c7e236a6d802"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L373)

<a id="rule-4614a5049402f"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L395)

<a id="rule-4755948d0479c"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L417)

<a id="rule-bde93379ee12a"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L197)

<a id="rule-2e42dde9898cb"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L219)

<a id="rule-510539f12cb11"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L241)

<a id="rule-4990cb3c4c28f"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L263)

<a id="rule-563899c94be8a"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L285)

<a id="rule-5be8b034d8c0a"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L307)

<a id="rule-094dc1253645a"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L329)

<a id="rule-a57316fed83db"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L351)

<a id="rule-0f77592074b37"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L373)

<a id="rule-f1e02a533ba36"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L395)

<a id="rule-15ba775b1cdc8"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L417)

<a id="rule-5ce59a16dfbb0"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L140)

<a id="rule-f66ae53b4ca4e"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L156)

<a id="rule-4caba471c6770"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/ldsm.cu#L173)

<a id="rule-9b689be078945"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L140)

<a id="rule-27ea9a0a1d611"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L156)

<a id="rule-ac9ebcee51a2e"></a> `SM80_CuTe_Ampere / Ldsm`。启动 `ldsm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L173)

<a id="rule-6810939cf9c3c"></a> `SM75_CuTe_Turing / Movm`。启动 `movm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/movm.cu#L141)

<a id="rule-b22ceaa4f406c"></a> `SM75_CuTe_Turing / Movm`。启动 `movm_test_device_cute`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, int(size(tiled_copy))`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/turing/movm.cu#L141)

<a id="rule-570ad50919dd2"></a> `SM75_CuTe_Turing / Movm`。启动 `movm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/movm.cu#L117)

<a id="rule-624fad58dbc7f"></a> `SM75_CuTe_Turing / Movm`。启动 `movm_test_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/turing/movm.cu#L117)

<a id="rule-96d08688e85a8"></a> `SM80_CuTe_Ampere / CpSync`。启动 `test2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, count, sizeof(double) * count`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cp_sync.cu#L94)

<a id="rule-6791a212d6597"></a> `SM80_CuTe_Ampere / CpSync`。启动 `test2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, count, sizeof(double) * count`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cp_sync.cu#L94)

<a id="rule-4e479bc42615d"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L216)

<a id="rule-0aa75a3980939"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L333)

<a id="rule-d5f1c5f092698"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L453)

<a id="rule-e481ece0f659e"></a> `PredicatedTileIterator / volta_tensor_op_64x64x32_64x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L570)

<a id="rule-3b96ca5d1817b"></a> `PredicatedTileIterator / volta_tensor_op_64x128x32_32x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L686)

<a id="rule-58de75818c2ab"></a> `PredicatedTileIterator / volta_tensor_op_128x256x32_64x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L803)

<a id="rule-ab8b64b980775"></a> `PredicatedTileIterator / volta_tensor_op_256x128x32_64x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L869)

<a id="rule-a053140d95da6"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L987)

<a id="rule-c7dd28059e9a4"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1104)

<a id="rule-4b1c968c5427f"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L216)

<a id="rule-4c80a1e181f7b"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L333)

<a id="rule-732ebf852d922"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L453)

<a id="rule-d1f2a54f1ef78"></a> `PredicatedTileIterator / volta_tensor_op_64x64x32_64x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L570)

<a id="rule-2fedb85753a38"></a> `PredicatedTileIterator / volta_tensor_op_64x128x32_32x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L686)

<a id="rule-cd657388dd870"></a> `PredicatedTileIterator / volta_tensor_op_128x256x32_64x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L803)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
