# cudaOccupancyMaxActiveBlocksPerMultiprocessor · 调用时的参数与作用域

按本 kernel、每 CTA 线程数和动态共享内存计算每 SM 的可驻留块数。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-333c952b7348da"></a> 调用未传显式数据参数。 [ssd.hpp 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/device/ssd.hpp#L139)

<a id="args-b7b7f16e89db34"></a> 输出块数/SM为 `&ctas_per_sm`，kernel为 `kernel`，threads/block为 `Kernel_traits::THREADS_PER_CTA`，动态 shared B/block为 `Kernel_traits::SMEM_BYTES`。 [ln_bwd_kernels.cuh 第 486 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L486)

<a id="args-ef9dae7720b581"></a> 输出块数/SM为 `&ctas_per_sm`，kernel为 `kernel`，threads/block为 `Kernel_traits::THREADS_PER_CTA`，动态 shared B/block为 `Kernel_traits::SMEM_BYTES_FWD`。 [ln_fwd_kernels.cuh 第 236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_fwd_kernels.cuh#L236)

<a id="args-9821b91a248d9d"></a> 输出块数/SM为 `&max_active_blocks`，kernel为 `cutlass::Kernel<GemmKernel>`，threads/block为 `GemmKernel::kThreadCount`，动态 shared B/block为 `smem_size`。 [compute_occupancy.h 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/compute_occupancy.h#L68)

<a id="args-b8899936b65874"></a> 输出块数/SM为 `&max_active_blocks`，kernel为 `cutlass::device_kernel<GemmKernel>`，threads/block为 `128 * (GemmKernel::NumLoadWarpGroups + GemmKernel::NumMmaWarpGroups)`，动态 shared B/block为 `smem_size`。 [compute_occupancy.h 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/compute_occupancy.h#L64)

<a id="args-2ad29f9a75bffd"></a> 输出块数/SM为 `&max_active_blocks`，kernel为 `fused_moe::run_global<GemmType>`，threads/block为 `GemmType::kThreadCount`，动态 shared B/block为 `smem_size`。 [fused_moe_gemm_launcher_sm80.inl 第 66 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/fused_moe_gemm_launcher_sm80.inl#L66)

<a id="args-68a92494663239"></a> 输出块数/SM为 `&numBlocks`，kernel为 `kernel`，threads/block为 `threadsPerBlock`，动态 shared B/block为 `dynamicSmemSize`。 [moeUtils.cu 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cuteDslKernels/moeUtils.cu#L59)

<a id="args-02d10a4bf68441"></a> `BaseGrouped`：输出块数/SM为 `&max_active_blocks`，kernel为 `Kernel<BaseKernel>`，threads/block为 `BaseKernel::kThreadCount`，动态 shared B/block为 `smem_size`。 [base_grouped.h 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L237)

<a id="args-d4186bbe1e4d80"></a> `ConvUniversalAdapter`：输出块数/SM为 `&max_active_blocks`，kernel为 `device_kernel<ConvKernel>`，threads/block为 `ConvKernel::MaxThreadsPerBlock`，动态 shared B/block为 `smem_size`。 [conv_universal_adapter.hpp 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L210)

<a id="args-a02a5848ec53d9"></a> `FMHA`：输出块数/SM为 `&max_active_blocks`，kernel为 `device_kernel<Kernel>`，threads/block为 `Kernel::MaxThreadsPerBlock`，动态 shared B/block为 `smem_size`。 [fmha.hpp 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/fmha.hpp#L134)

<a id="args-5d4354998c74be"></a> `GemmUniversalAdapter`：输出块数/SM为 `&max_active_blocks`，kernel为 `device_kernel<GemmKernel>`，threads/block为 `GemmKernel::MaxThreadsPerBlock`，动态 shared B/block为 `smem_size`。 [gemm_universal_adapter.h 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L293)

<a id="args-2cdb959a839835"></a> `KernelTraits`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_threads`，动态 shared B/block为 `smem_size`。 [prefill.cuh 第 2150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2150)

<a id="args-db16d0c410a5a0"></a> `Params`：输出块数/SM为 `&max_active_blocks`，kernel为 `device_kernel<Kernel>`，threads/block为 `Kernel::MaxThreadsPerBlock`，动态 shared B/block为 `smem_size`。 [sm100_mla.hpp 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L182)

<a id="args-4521e9c1e2205c"></a> `Params`：输出块数/SM为 `&max_active_blocks`，kernel为 `run_global<GemmType>`，threads/block为 `GemmType::kThreadCount`，动态 shared B/block为 `smem_size`。 [fused_moe_kernel.cuh 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L181)

<a id="args-412c16eb343763"></a> `Result`：输出块数/SM为 `&active_blocks`，kernel为 `kernel`，threads/block为 `threads`，动态 shared B/block为 `dynamic_smem_bytes`。 [gpu_pipe_microbench.cu 第 427 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L427)

<a id="args-33785980b3f8cd"></a> `RopeQuantizeAppendPagedKVCacheParams`：输出块数/SM为 `&num_blocks_per_sm_0`，kernel为 `kernel_0`，threads/block为 `num_threads`，动态 shared B/block为 `/*smem_size=*/0`。 [pos_enc.cuh 第 1348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1348)

<a id="args-fadfdf07652cb9"></a> `SSD`：输出块数/SM为 `&max_active_blocks`，kernel为 `device_kernel<Kernel>`，threads/block为 `Kernel::MaxThreadsPerBlock`，动态 shared B/block为 `smem_size`。 [ssd.hpp 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/device/ssd.hpp#L130)

<a id="args-47751ab855feea"></a> `SmVersionCacheTag`：输出块数/SM为 `&max_sm_occupancy`，kernel为 `kernel_ptr`，threads/block为 `block_threads`，动态 shared B/block为 `dynamic_smem_bytes`。 [util_device.cuh 第 597 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_device.cuh#L597)

<a id="args-8e8be782c9d4cc"></a> `TripleChevronFactory`：输出块数/SM为 `&sm_occupancy`，kernel为 `kernel_ptr`，threads/block为 `block_size`，动态 shared B/block为 `dynamic_smem_bytes`。 [cuda_runtime.cuh 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/launcher/cuda_runtime.cuh#L59)

<a id="args-c25c11658cc0b6"></a> `Universal`：输出块数/SM为 `&max_active_blocks`，kernel为 `device_kernel<Kernel>`，threads/block为 `Kernel::MaxThreadsPerBlock`，动态 shared B/block为 `smem_size`。 [device_universal.hpp 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/device_universal.hpp#L135)

<a id="args-ab89cbdea3b97f"></a> `alignas`：输出块数/SM为 `&activeBlocks`，kernel为 `AirTopPRenormRadixKernel<IsDeterministic`，threads/block为 `T>`，动态 shared B/block为 `BLOCK_SIZE`，`0`。 [air_top_p.cuh 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L464)

<a id="args-0bac9105cb8ce9"></a> `benchmark_op_t`：输出块数/SM为 `&max_blocks_per_SM`，kernel为 `kernel`，threads/block为 `block_size`，动态 shared B/block为 `0`。 [warp_reduce_base.cuh 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/warp_reduce_base.cuh#L34)

<a id="args-3fe0fe575e5e78"></a> `ifndef FLASHINFER_ATTENTION_SCHEDULER_CUH_`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_threads`，动态 shared B/block为 `smem_size`。 [scheduler.cuh 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L180)

<a id="args-7855e0f595b150"></a> `ifndef FLASHINFER_CASCADE_CUH_`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_threads`，动态 shared B/block为 `smem_size`。 [cascade.cuh 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L707)

<a id="args-013e9ab60bfde4"></a> `ifndef FLASHINFER_DECODE_CUH_`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_threads`，动态 shared B/block为 `smem_size`。 [decode.cuh 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L707)

<a id="args-caebdba96ce827"></a> `ifndef FLASHINFER_NORM_CUH_`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_warps * 32`，动态 shared B/block为 `smem_size`。 [norm.cuh 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L367)

<a id="args-c1abf78e684d8e"></a> `paged_kv_mla_t`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_threads`，动态 shared B/block为 `smem_size`。 [page.cuh 第 578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/page.cuh#L578)

<a id="args-a2255fe3ab8a56"></a> `paged_kv_t`：输出块数/SM为 `&num_blocks_per_sm`，kernel为 `kernel`，threads/block为 `num_threads`，动态 shared B/block为 `smem_size`。 [page.cuh 第 349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/page.cuh#L349)

<a id="args-39dfd4baa8b7ff"></a> `stream_registry_factory_t`：输出块数/SM为 `&sm_occupancy`，kernel为 `kernel_ptr`，threads/block为 `block_size`，动态 shared B/block为 `dynamic_smem_bytes`。 [catch2_test_env_launch_helper.h 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L137)

[返回cudaOccupancyMaxActiveBlocksPerMultiprocessor 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
