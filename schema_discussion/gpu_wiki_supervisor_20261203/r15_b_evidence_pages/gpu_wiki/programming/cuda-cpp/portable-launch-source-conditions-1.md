# PORTABLE · 实际启动几何（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-dcad1fc5a33bd"></a> `mat_transpose`。启动 `2d_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L361)

<a id="rule-76db2dda48185"></a> `kernel_chain_fused`。启动 `::swap`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `4, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stress/kernel_chain_fused.cu#L61)

<a id="rule-a01cc910939fa"></a> `kernel_chain_fused`。启动 `::swap`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `4, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stress/kernel_chain_fused.cu#L62)

<a id="rule-4d3cc79c519a4"></a> `example_block_reduce_dyn_smem`。启动 `BlockReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `g_grid_size, BLOCK_THREADS, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce_dyn_smem.cu#L150)

<a id="rule-9a6de4c332379"></a> `example_block_reduce`。启动 `BlockReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `g_grid_size, BLOCK_THREADS`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce.cu#L156)

<a id="rule-402254e8b795a"></a> `example_block_radix_sort`。启动 `BlockSortKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `g_grid_size, BLOCK_THREADS`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L187)

<a id="rule-39e9ea85f7e31"></a> `example_block_radix_sort`。启动 `BlockSortKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `g_grid_size, BLOCK_THREADS`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L210)

<a id="rule-45bc13dc3e792"></a> `main`。启动 `HybridAlltoAllKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `NCCL_DEVICE_CTA_COUNT, NCCL_DEVICE_THREADS_PER_CTA, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/03_alltoall_hybrid/main.cu#L246)

<a id="rule-f0b389416f0c3"></a> `catch2_test_block_scan_api`。启动 `InclusiveBlockScanKernelAggregate`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, block_num_threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan_api.cu#L103)

<a id="rule-10828dabbf69f"></a> `catch2_test_block_scan_api`。启动 `InclusiveBlockScanKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, block_num_threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan_api.cu#L48)

<a id="rule-f73c68e2aeb1d"></a> `basic_gemm`。启动 `InitializeMatrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L185)

<a id="rule-d72163b7cc7bc"></a> `basic_gemm`。启动 `InitializeMatrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/00_basic_gemm/basic_gemm.cu#L185)

<a id="rule-c346f32417429"></a> `basic_syrk`。启动 `InitializeMatrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/31_basic_syrk/basic_syrk.cu#L206)

<a id="rule-e23be2e2c8323"></a> `basic_syrk`。启动 `InitializeMatrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/31_basic_syrk/basic_syrk.cu#L206)

<a id="rule-b115b13a67a1b"></a> `basic_trmm`。启动 `InitializeMatrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/32_basic_trmm/basic_trmm.cu#L215)

<a id="rule-1aa20454d9c4a"></a> `basic_trmm`。启动 `InitializeMatrix_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/32_basic_trmm/basic_trmm.cu#L215)

<a id="rule-4fd399202d51c"></a> `jacobi`。启动 `JacobiMethod`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L377)

<a id="rule-4315bd6d6d064"></a> `jacobi`。启动 `JacobiMethod`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L381)

<a id="rule-18f6e5d5c8e53"></a> `jacobi`。启动 `JacobiMethod`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L458)

<a id="rule-c644e6a01eacd"></a> `jacobi`。启动 `JacobiMethod`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L462)

<a id="rule-356f548cd1aca"></a> `jacobi_cudastf`。启动 `JacobiMethod`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L238)

<a id="rule-183c56838d0c6"></a> `jacobi_cudastf`。启动 `JacobiMethod`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `nblocks, nthreads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L243)

<a id="rule-5aa916d15198e"></a> `main`。启动 `PureGinAlltoAllKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `NCCL_DEVICE_CTA_COUNT, NCCL_DEVICE_THREADS_PER_CTA, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/02_alltoall_gin/main.cu#L222)

<a id="rule-f86696ca73f97"></a> `basic_gemm`。启动 `ReferenceGemm_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L278)

<a id="rule-075394b0f3492"></a> `basic_gemm`。启动 `ReferenceGemm_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/00_basic_gemm/basic_gemm.cu#L278)

<a id="rule-9fa0890c66598"></a> `basic_syrk`。启动 `ReferenceSyrk_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/31_basic_syrk/basic_syrk.cu#L293)

<a id="rule-405ebb5826f9e"></a> `basic_syrk`。启动 `ReferenceSyrk_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/31_basic_syrk/basic_syrk.cu#L293)

<a id="rule-9c62157c72c5d"></a> `basic_trmm`。启动 `ReferenceTrmm_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/32_basic_trmm/basic_trmm.cu#L305)

<a id="rule-149a0b6f91af3"></a> `basic_trmm`。启动 `ReferenceTrmm_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/32_basic_trmm/basic_trmm.cu#L305)

<a id="rule-08c13df616c8f"></a> `launch_templates`。启动 `TEMPLATE_FUNC`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size_base, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L504)

<a id="rule-a816a427027aa"></a> `elementwise`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L155)

<a id="rule-6b675494d5c26"></a> `elementwise`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L166)

<a id="rule-06eabcbe40091"></a> `elementwise`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L177)

<a id="rule-215996df3aee4"></a> `elu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L140)

<a id="rule-69e545a78e3a7"></a> `elu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L150)

<a id="rule-0899fb057b6b4"></a> `elu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L160)

<a id="rule-8c33ef1b988d2"></a> `embedding`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L108)

<a id="rule-c75c220c72447"></a> `gelu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L207)

<a id="rule-49035e161143e"></a> `gelu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L217)

<a id="rule-aba8f425e6408"></a> `gelu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L227)

<a id="rule-8f6340fd217b4"></a> `hardshrink`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L147)

<a id="rule-1b69d2916f31d"></a> `hardshrink`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L157)

<a id="rule-1fcb3564182fb"></a> `hardshrink`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L167)

<a id="rule-b16a4d884f581"></a> `hardswish`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L148)

<a id="rule-a1d8b67bc078b"></a> `hardswish`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L158)

<a id="rule-da652acffc1c2"></a> `hardswish`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L168)

<a id="rule-678e8d07114fd"></a> `histogram`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/histogram/histogram.cu#L67)

<a id="rule-6b318b1616481"></a> `mat_transpose`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L346)

<a id="rule-d155090bc979d"></a> `relu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.cu#L130)

<a id="rule-bc0e0f2786e6e"></a> `relu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.cu#L140)

<a id="rule-d95f95823ea9b"></a> `relu`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.cu#L150)

<a id="rule-47f461a723112"></a> `sigmoid`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.cu#L171)

<a id="rule-59804b91124fc"></a> `sigmoid`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.cu#L181)

<a id="rule-f469cb2a267d4"></a> `sigmoid`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.cu#L191)

<a id="rule-6ccadd46d7ced"></a> `swish`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L131)

<a id="rule-973ba2857ad86"></a> `swish`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L141)

<a id="rule-e137b931dbb59"></a> `swish`。启动 `_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L151)

<a id="rule-4bd4d37aefbe0"></a> `strassen`。启动 `add_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L102)

<a id="rule-a6934fc1eadb3"></a> `kernel`。启动 `add_one_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda-cutlass/kernel.cu#L12)

<a id="rule-bedebfec86136"></a> `kernel`。启动 `add_one_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda-native/kernel.cu#L11)

<a id="rule-b113259062c09"></a> `kernel`。启动 `add_one_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `(n + 255) / 256, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda/kernel.cu#L10)

<a id="rule-b6548f24dfc09"></a> `sum_multiple_places`。启动 `add_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_multiple_places.cu#L45)

<a id="rule-5871e52f0b91c"></a> `write_back_after_redux`。启动 `add_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/write_back_after_redux.cu#L53)

<a id="rule-470cf56f28b8b"></a> `successive_reductions`。启动 `add_val`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/successive_reductions.cu#L54)

<a id="rule-1fb86f21e001b"></a> `04-fibonacci-run_once`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/04-fibonacci-run_once.cu#L62)

<a id="rule-d64b6fbb51c13"></a> `04-fibonacci`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/04-fibonacci.cu#L58)

<a id="rule-f1d49abcd8de9"></a> `redundant_data_different_modes`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/redundant_data_different_modes.cu#L39)

<a id="rule-f0cb0901e05ee"></a> `many_inc`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/many_inc.cu#L39)

<a id="rule-54ca1bde86d62"></a> `redux_test`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/redux_test.cu#L29)

<a id="rule-0648007fb78b9"></a> `redux_test`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/redux_test.cu#L33)

<a id="rule-77463ecbdff62"></a> `redux_test2`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/redux_test2.cu#L52)

<a id="rule-17ecd1c5b4447"></a> `redux_test2`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/redux_test2.cu#L62)

<a id="rule-2fbfe1cf1c2e7"></a> `mix_stream_and_graph`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/mix_stream_and_graph.cu#L66)

<a id="rule-3e32f0c11a752"></a> `mix_stream_and_graph_2`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/mix_stream_and_graph_2.cu#L88)

<a id="rule-f4f0370f852be"></a> `mix_stream_and_graph_2`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/mix_stream_and_graph_2.cu#L91)

<a id="rule-238f111f47bdd"></a> `mix_stream_and_graph_2`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/mix_stream_and_graph_2.cu#L97)

<a id="rule-907e3e35095ca"></a> `mix_stream_and_graph_2`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/mix_stream_and_graph_2.cu#L100)

<a id="rule-c41d24bae9fa0"></a> `slice2d_reduction`。启动 `add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 32, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/slice2d_reduction.cu#L42)

<a id="rule-9ac2aab9d25dd"></a> `annotated_ptr_bench.pass`。启动 `annotated_ptr_timing`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L112)

<a id="rule-f9145014e9279"></a> `annotated_ptr_bench.pass`。启动 `annotated_ptr_timing`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L126)

<a id="rule-a7c2355eb32f6"></a> `interop_cuda`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/interop_cuda.cu#L60)

<a id="rule-7524a4d1e5a04"></a> `legacy_to_stf`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L85)

<a id="rule-28479141f8976"></a> `legacy_to_stf`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L111)

<a id="rule-7d0f92d637171"></a> `legacy_to_stf`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L138)

<a id="rule-3ccabf03d3b66"></a> `legacy_to_stf`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L163)

<a id="rule-6f63f1df1b951"></a> `interop_cuda`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/interop_cuda.cu#L67)

<a id="rule-6942321ec52e5"></a> `legacy_to_stf`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 32, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/local_stf/legacy_to_stf.cu#L67)

<a id="rule-33b01ad770d11"></a> `axpy-threads-graph-capture`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `128, 64, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-graph-capture.cu#L54)

<a id="rule-0b1f10705fc0d"></a> `01-axpy`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/01-axpy.cu#L62)

<a id="rule-12c6f58d9fba2"></a> `02-axpy-host_launch`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/02-axpy-host_launch.cu#L65)

<a id="rule-2a0874959de93"></a> `axpy-annotated`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/axpy-annotated.cu#L72)

<a id="rule-b16a89a4d8e30"></a> `explicit_data_places`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/explicit_data_places.cu#L77)

<a id="rule-e66b8a60d9f06"></a> `managed`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/managed.cu#L77)

<a id="rule-30c3b495b5dc8"></a> `managed_from_shape`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/managed_from_shape.cu#L80)

<a id="rule-6f159ee09cc24"></a> `managed_from_user`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/managed_from_user.cu#L80)

<a id="rule-9c5067a4e44da"></a> `axpy-threads-2`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-2.cu#L84)

<a id="rule-fd3467e164ffc"></a> `axpy-threads-pfor`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-pfor.cu#L90)

<a id="rule-33e7c3ee973ad"></a> `axpy-threads`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads.cu#L88)

<a id="rule-058737f1bb593"></a> `01-axpy-places`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/01-axpy-places.cu#L98)

<a id="rule-0ede4cc506340"></a> `data_from_device`。启动 `axpy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device.cu#L61)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
