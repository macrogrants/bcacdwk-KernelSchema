# PORTABLE · 实际启动几何（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7458e53452ad3"></a> `Testbed::run`。启动 `test::gemm::threadblock::kernel_mma`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L304)

<a id="rule-4166bd8477ca4"></a> `Testbed::run`。启动 `test::gemm::threadblock::kernel_mma`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed_slicedk.h#L303)

<a id="rule-7953c0e9b5ecc"></a> `Testbed::run`。启动 `test::gemm::threadblock::kernel_mma`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed_slicedk.h#L303)

<a id="rule-2a11eafe189e9"></a> `Testbed::run`。启动 `test::gemm::threadblock::kernel_multistage_mma`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, 0`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L320)

<a id="rule-fb3510119986a"></a> `Testbed::run`。启动 `test::gemm::threadblock::kernel_multistage_mma`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, 0`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L320)

<a id="rule-aaceadd87f7b8"></a> `Testbed::run`。分支 `编译分支 0`。启动 `cutlass::gemm::kernel::testbed_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(1, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/testbed.h#L239)

<a id="rule-ce2bcb4cedb68"></a> `Testbed::run`。分支 `编译分支 0`。启动 `cutlass::gemm::kernel::testbed_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(1, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/testbed.h#L239)

<a id="rule-0c86af7cc2437"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L886)

<a id="rule-7f452672c1841"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L909)

<a id="rule-60942c10ce50f"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L942)

<a id="rule-42e474c1f5a13"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L886)

<a id="rule-42f92b4aaf8e8"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L909)

<a id="rule-7bcca883eafb1"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L942)

<a id="rule-90df3673452af"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L886)

<a id="rule-b28d1a02cd883"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L909)

<a id="rule-35d70830ee7b2"></a> `TestbedAttention::profile`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `p.getBlocksGrid(), p.getThreadsGrid(), smem_bytes`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L942)

<a id="rule-2d45f66d83620"></a> `TestbedComplex::run`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L530)

<a id="rule-fac124fc45632"></a> `TestbedComplex::run`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L530)

<a id="rule-f4ed459713261"></a> `TestbedPlanarComplex::run`。启动 `test::gemm::threadblock::kernel_mma_planar_complex`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L282)

<a id="rule-6ff7a173d151a"></a> `TestbedPlanarComplex::run`。启动 `test::gemm::threadblock::kernel_mma_planar_complex`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L282)

<a id="rule-3c9939d9af928"></a> `Testbed_reduce_device::run`。启动 `kernel_reduce`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(1, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/testbed.h#L209)

<a id="rule-b1dd5ccf95704"></a> `Testbed_reduce_device::run`。启动 `kernel_reduce`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(1, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/testbed.h#L209)

<a id="rule-948c2db40e363"></a> `TransformTestbed::run`。启动 `kernel_transform`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L861)

<a id="rule-2dceba45f3a33"></a> `TransformTestbed::run`。启动 `kernel_transform`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L861)

<a id="rule-d1c201e3b157f"></a> `TransformedTestbedComplex::run`。启动 `kernel_transform`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1075)

<a id="rule-890e77766431a"></a> `TransformedTestbedComplex::run`。启动 `kernel_transform`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1075)

<a id="rule-480cdd1500664"></a> `Trmm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L499)

<a id="rule-0816514cf21a7"></a> `Trmm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L498)

<a id="rule-084cf0b8f2762"></a> `Trmm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L499)

<a id="rule-b8ddfd25a21fa"></a> `Trmm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L499)

<a id="rule-fb24a2ff85286"></a> `Trmm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L499)

<a id="rule-d8de68761bf3a"></a> `__align__`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L443)

<a id="rule-014d7950da808"></a> `__hyperloglog_impl::__clear_async`。分支 `编译分支 _CUDAX___CUCO___HYPERLOGLOG_IMPL_CUH`。启动 `::cuda::experimental::cuco::__hyperloglog_ns::__clear`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, __block_size, 0, __stream.get()`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hyperloglog/hyperloglog_impl.cuh#L155)

<a id="rule-aa4e99a6736a3"></a> `__hyperloglog_impl::__merge_async`。分支 `编译分支 _CUDAX___CUCO___HYPERLOGLOG_IMPL_CUH`。启动 `::cuda::experimental::cuco::__hyperloglog_ns::__merge`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, __block_size, 0, __stream.get()`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hyperloglog/hyperloglog_impl.cuh#L371)

<a id="rule-6e01c14d450a2"></a> `basic_test_cluster`。启动 `examples_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dimensions, block_dimensions`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L489)

<a id="rule-b3ff932349475"></a> `basic_test_cluster`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L337)

<a id="rule-82295e8856957"></a> `basic_test_cluster`。启动 `rank_kernel_cg`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(2, 2, 2), 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L373)

<a id="rule-c51b325cf6fdf"></a> `basic_test_cluster`。启动 `rank_kernel_optimized`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(2, 2, 2), 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L375)

<a id="rule-ffade349cdc47"></a> `basic_test_cluster`。启动 `rank_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(2, 2, 2), 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L371)

<a id="rule-6db3f3116bea5"></a> `blocking_kernel::block`。启动 `block_stream`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, m_stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L52)

<a id="rule-b0657e8fbdc3b"></a> `calculate_problem_sizes<T, 1, Bitpatterns>::run`。启动 `generate_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `problem_size / 256, 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/host_device_comparison.h#L101)

<a id="rule-7ce55fbbf16ec"></a> `custom_max_op`。启动 `InclusiveWarpScanPartialKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, num_warps * 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L201)

<a id="rule-ca285c2f66399"></a> `custom_sum_op`。启动 `InclusiveWarpScanPartialKernelAggr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, num_warps * 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L278)

<a id="rule-b5887579cd659"></a> `decomposer_t`。启动 `sort_keys_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L949)

<a id="rule-18a8d8bf38cc3"></a> `decomposer_t`。启动 `sort_keys_blocked_to_striped_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L981)

<a id="rule-cc912e711b85d"></a> `decomposer_t`。启动 `sort_keys_blocked_to_striped`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L977)

<a id="rule-9377999477685"></a> `decomposer_t`。启动 `sort_keys_descending_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L957)

<a id="rule-8a8cf4df8a265"></a> `decomposer_t`。启动 `sort_keys_descending_blocked_to_striped_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L997)

<a id="rule-8496a52871b34"></a> `decomposer_t`。启动 `sort_keys_descending_blocked_to_striped`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L993)

<a id="rule-f554e8dd9fe0b"></a> `decomposer_t`。启动 `sort_keys_descending`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L953)

<a id="rule-a2968412152e6"></a> `decomposer_t`。启动 `sort_keys`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L945)

<a id="rule-9ac45e2e8b433"></a> `decomposer_t`。启动 `sort_pairs_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L965)

<a id="rule-2f8a2787d5554"></a> `decomposer_t`。启动 `sort_pairs_blocked_to_striped_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L989)

<a id="rule-39957a54c11f2"></a> `decomposer_t`。启动 `sort_pairs_blocked_to_striped`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L985)

<a id="rule-71a6724f6cfd5"></a> `decomposer_t`。启动 `sort_pairs_descending_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L973)

<a id="rule-1ef64921d9511"></a> `decomposer_t`。启动 `sort_pairs_descending_blocked_to_striped_bits`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L1005)

<a id="rule-ff2f5b810ffd9"></a> `decomposer_t`。启动 `sort_pairs_descending_blocked_to_striped`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L1001)

<a id="rule-da01a3e5a3e66"></a> `decomposer_t`。启动 `sort_pairs_descending`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L969)

<a id="rule-25cd3edb3a771"></a> `decomposer_t`。启动 `sort_pairs`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_custom.cu#L961)

<a id="rule-4f3b22afc1e20"></a> `dispatch_histogram::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `DeviceHistogramInitKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L311)

<a id="rule-12d50424f6a87"></a> `dispatch_histogram::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `histogram_sweep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `{%d, %d, %d}, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L329)

<a id="rule-46fad403afa55"></a> `dispatch_t::InvokePasses`。分支 `编译分支 CUB_DETAIL_DEBUG_ENABLE_LOG`。启动 `DeterministicDeviceReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L305)

<a id="rule-c49e99d0ee519"></a> `dispatch_t::InvokePasses`。分支 `编译分支 CUB_DETAIL_DEBUG_ENABLE_LOG`。启动 `DeterministicDeviceReduceSingleTileKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L341)

<a id="rule-2fa3440eb0d09"></a> `dispatch_t::InvokeSingleTile`。分支 `编译分支 CUB_DETAIL_DEBUG_ENABLE_LOG`。启动 `DeterministicDeviceReduceSingleTileKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L189)

<a id="rule-6bc883f869efc"></a> `dispatch_t::invoke_dynamic_block_size`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `detail::for_each::dynamic_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L69)

<a id="rule-23ab7c7f9fcbc"></a> `dispatch_t::invoke_static_block_size`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `detail::for_each::static_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L108)

<a id="rule-240a3de66bf33"></a> `hashtable_fusion_t::op`。分支 `条件分支 (e.affine_data_place().is_host())，前项的 else 分支`。启动 `gpu_merge_hashtable`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hashtable/fusion_reduction.cu#L62)

<a id="rule-2f334eeba31f2"></a> `hybrid_ep::combine`。启动 `combine_kernel_ptr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `NUM_OF_BLOCKS, BLOCK_DIM, SMEM_SIZE, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4608)

<a id="rule-f84d78980cb15"></a> `hybrid_ep::dispatch`。启动 `dispatch_kernel_ptr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `NUM_OF_BLOCKS, BLOCK_DIM, SMEM_SIZE, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4505)

<a id="rule-59ba1e5123dab"></a> `if TEST_HALF_T() &#124;&#124; TEST_BF_T()`。分支 `编译分支 TEST_HALF_T() &#124;&#124; TEST_BF_T()`。启动 `thread_reduce_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_partial.cu#L216)

<a id="rule-9f84ba842aae7"></a> `if TEST_HALF_T() &#124;&#124; TEST_BF_T()`。分支 `编译分支 TEST_HALF_T() &#124;&#124; TEST_BF_T()`。启动 `thread_scan_exclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L305)

<a id="rule-865dd29442f53"></a> `if TEST_HALF_T() &#124;&#124; TEST_BF_T()`。分支 `编译分支 TEST_HALF_T() &#124;&#124; TEST_BF_T()`。启动 `thread_scan_inclusive_partial_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L310)

<a id="rule-b8108a3e145bc"></a> `if _CCCL_STD_VER >= 2023`。分支 `编译分支 _CCCL_STD_VER >= 2023`。启动 `thread_scan_exclusive_partial_kernel_mdspan`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L366)

<a id="rule-4108020778635"></a> `if _CCCL_STD_VER >= 2023`。分支 `编译分支 _CCCL_STD_VER >= 2023`。启动 `thread_scan_inclusive_partial_kernel_mdspan`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L366)

<a id="rule-f986c84ab787a"></a> `ifndef LAUNCH_KERNEL & alternate(ifndef DISABLE_SM90_FEATURES) else`。分支 `编译分支 LAUNCH_KERNEL，编译分支 DISABLE_SM90_FEATURES，前项的 else 分支`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `__num_sms, __num_threads, 0, __stream`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/launch.cuh#L55)

<a id="rule-e642b227238ec"></a> `inner_t`。分支 `编译分支 UNITTESTED_FILE，编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()`。启动 `reserved::unit_test_thread_hierarchy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `config[1], config[2]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L435)

<a id="rule-1b2001b775c5a"></a> `parallel_for_scope::do_parallel_for_redux`。分支 `编译分支 !defined(CUDASTF_DISABLE_CODE_GENERATION) && _CCCL_CUDA_COMPILATION()，条件分支 (n == 0)，条件分支 (::std::is_same_v<context, stream_ctx>)`。启动 `loop_redux_empty_shape`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L732)

<a id="rule-a81a76f645e90"></a> `scalar`。分支 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILATION()`。启动 `reserved::dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L824)

<a id="rule-0b44c193bd3c8"></a> `scalar`。分支 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILATION()`。启动 `reserved::dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L829)

<a id="rule-55b1c336ac42d"></a> `scalar`。分支 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILATION()`。启动 `reserved::dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L847)

<a id="rule-22b2d1f4c5042"></a> `scalar`。分支 `编译分支 UNITTESTED_FILE，编译分支 _CCCL_CUDA_COMPILATION()`。启动 `reserved::dummy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L852)

<a id="rule-dc9b1b0c25e78"></a> `scalar::operator+=`。启动 `scalar_add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L198)

<a id="rule-bbcb3b572b2b5"></a> `scalar::operator-`。启动 `scalar_minus`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L209)

<a id="rule-70d138f136de0"></a> `scalar::operator-`。启动 `scalar_minus`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/scalar_div.cu#L90)

<a id="rule-47de09eaf55a8"></a> `scalar::operator/`。启动 `scalar_div`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L188)

<a id="rule-1580e3adb68aa"></a> `scalar::operator/`。启动 `scalar_div`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/scalar_div.cu#L79)

<a id="rule-551da7acc5bcb"></a> `scalar_sum_t::init_op`。分支 `条件分支 (e.affine_data_place().is_host())，前项的 else 分支`。启动 `set_value`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_multiple_places_no_refvalue.cu#L72)

<a id="rule-8831403a61d8f"></a> `scalar_sum_t::op`。分支 `条件分支 (e.affine_data_place().is_host())，前项的 else 分支`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_multiple_places_no_refvalue.cu#L57)

<a id="rule-50a27117f6966"></a> `scalar_sum_t::stream_init_op`。启动 `set_value`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum.cu#L77)

<a id="rule-02d91232f17d2"></a> `scalar_sum_t::stream_init_op`。启动 `set_value`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_array.cu#L64)

<a id="rule-9169a5e76a8b0"></a> `scalar_sum_t::stream_redux_op`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum.cu#L65)

<a id="rule-e7f273d854b16"></a> `scalar_sum_t::stream_redux_op`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_array.cu#L52)

<a id="rule-dff69a42dff9a"></a> `sum_op`。启动 `InclusiveWarpScanKernelAggr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, num_warps * 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L124)

<a id="rule-3a1df8a33f734"></a> `sum_op`。启动 `InclusiveWarpScanKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, num_warps * 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L68)

<a id="rule-d7287bd62d79d"></a> `test_spec`。启动 `test_bit_packed_counter_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_memcpy_bitpacked_counter.cu#L98)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
