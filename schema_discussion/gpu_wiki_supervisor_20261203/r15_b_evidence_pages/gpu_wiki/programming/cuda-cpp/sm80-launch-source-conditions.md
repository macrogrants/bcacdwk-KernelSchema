# SM80 · 实际启动几何

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-544331810119d"></a> `fused_moe_gemm_launcher_sm80`。启动 `fused_moe::run_global`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, GemmType::kSmemSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/fused_moe_gemm_launcher_sm80.inl#L93)

<a id="rule-d77dd3c66aab2"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L353)

<a id="rule-8200de08a42c1"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L497)

<a id="rule-4ca2a7cc4ffa0"></a> `::gemm_nt`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L497)

<a id="rule-94df1c61a6836"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L429)

<a id="rule-64fd061eb6c18"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L574)

<a id="rule-a1bd5f12a29d5"></a> `::gemm_tn`。启动 `gemm_device`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L574)

<a id="rule-a5a64d8cd2e62"></a> `::gemm_tn`。启动 `kernel_fptr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L424)

<a id="rule-09a13e7d4e171"></a> `::gemm_tn`。启动 `kernel_fptr`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dimGrid, dimBlock, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L424)

<a id="rule-fae3009c3148a"></a> `SM80_Device_GemmGrouped_scheduler, 64x64x32_32x32x32`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。启动 `GroupedBatchedKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L298)

<a id="rule-a52d904a3b293"></a> `SM80_Device_GemmGrouped_scheduler, 64x64x32_32x32x32`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。启动 `GroupedBatchedKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L298)

[返回SM80 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-4df04178c)
