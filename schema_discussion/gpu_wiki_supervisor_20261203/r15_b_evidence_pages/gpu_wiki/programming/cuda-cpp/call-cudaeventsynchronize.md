# cudaEventSynchronize · 调用时的参数与作用域

主机等待该事件此前已记录的工作完成。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-74fc0df7b76f0d"></a> 调用未传显式数据参数。 [ada_fp8_gemm.cu 第 729 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L729)

<a id="args-18b8d64a6cbab1"></a> 等待的事件为 `_event_end_ ##tag`。 [utils.h 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L43)

<a id="args-10b912f8fe0f30"></a> 等待的事件为 `end`。 [utils.h 第 34 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L34)

<a id="args-9acfa568227182"></a> 等待的事件为 `stop`。 [ampere_gather_scatter_conv.cu 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L155)

<a id="args-6bb7b3c711ed48"></a> `BwdRunner`：等待的事件为 `events[1]`。 [88_hopper_fmha.cu 第 841 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L841)

<a id="args-29c4d0fbfc2ca7"></a> `CudaRAII`：等待的事件为 `cuda_raii.stop`。 [testbed_sparse_gemm_compressor.hpp 第 370 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L370)

<a id="args-b96baec6d9924b"></a> `DefaultKernel`：等待的事件为 `events[1]`。 [fused_multi_head_attention_backward.cu 第 272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L272)

<a id="args-8bad99297d6abb"></a> `DeviceBuffer`：等待的事件为 `events[1]`。 [77_blackwell_fmha.cu 第 838 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L838)

<a id="args-40855ccb776b5a"></a> `DistGpuTimer`：等待的事件为 `_stop[device]`。 [dist_gemm_helpers.h 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L116)

<a id="args-563906c40f7958"></a> `ExampleRunner`：等待的事件为 `events[1]`。 [77_blackwell_fmha_gen.cu 第 619 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L619)

<a id="args-520b76416cef62"></a> `FwdRunner`：等待的事件为 `events[1]`。 [88_hopper_fmha.cu 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L481)

<a id="args-3890b21136acdd"></a> `GPU_Clock`：等待的事件为 `stop_`。 [GPU_Clock.hpp 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/GPU_Clock.hpp#L55)

<a id="args-471b179355bd60"></a> `GpuTimer`：等待的事件为 `_stop`。 [helper.h 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L109)

<a id="args-b9491651d6f580"></a> `GpuTimer`：等待的事件为 `stop`。 [test_util.h 第 1423 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1423)

<a id="args-a9ccfbc036e226"></a> `GroupedMixedDtypeOptions`：等待的事件为 `stop`。 [grouped_mixed_dtype_utils.hpp 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L174)

<a id="args-eeffc0ad059e3a"></a> `MixedDtypeResult`：等待的事件为 `stop`。 [mixed_dtype_utils.hpp 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/mixed_dtype_utils.hpp#L157)

<a id="args-47d5cc4f6cecfd"></a> `Options`：等待的事件为 `events[1]`。 [quaternion_gemm.cu 第 367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L367)

<a id="args-75a5e6d7e58330"></a> `Result`：等待的事件为 `events[1]`。 [30_wgrad_split_k.cu 第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L663)

<a id="args-af39ad2f621d81"></a> `Runner`：等待的事件为 `events[1]`。 [77_blackwell_mla.cu 第 619 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L619)

<a id="args-e6a65e6fedd62a"></a> `SwigluStepAdaptor`：等待的事件为 `*(lora_params.memcpy_event_ptr)`。 [cutlass_fused_moe_kernels.cuh 第 3442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L3442)

<a id="args-316f011857ede2"></a> `Testbed`：等待的事件为 `events[1]`。 [gemm_permute.cu 第 752 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L752)

<a id="args-5540f171a1500d"></a> `TestbedAttention`：等待的事件为 `events[1]`。 [fused_multihead_attention_fixed_seqlen.cu 第 957 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L957)

<a id="args-4f3be071795719"></a> `TestbedGrouped`：等待的事件为 `events[1]`。 [gemm_grouped.cu 第 1369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1369)

<a id="args-1da555c9d620af"></a> `TestbedPlanarComplex`：等待的事件为 `events[1]`。 [planar_complex.cu 第 405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L405)

<a id="args-002e0a3790aa67"></a> `TestbedRunner`：等待的事件为 `events[1]`。 [ada_fp8_gemm.cu 第 727 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L727)

<a id="args-c614efe139a460"></a> `alternate(ifdef __CUDA_ARCH__) else`：等待的事件为 `stop`。 [annotated_ptr_bench.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L92)

<a id="args-b678eb06f3bea7"></a> `cuda_kernel_scope`：等待的事件为 `end_event`。 [cuda_kernel_scope.cuh 第 394 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L394)

<a id="args-fe5ab8e514d79c"></a> `host_launch_scope`：等待的事件为 `end_event`。 [host_launch_scope.cuh 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L150)

<a id="args-6c00e3e5c5aeb6"></a> `if CUTLASS_ENABLE_CUBLAS`：等待的事件为 `stopEvent`。 [cublas_helpers.cu 第 598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L598)

<a id="args-ad752eb1f5118a"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：等待的事件为 `stop_event`。 [nvshmem_worker.cpp 第 205 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L205)

<a id="args-4abb4c98287064"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：等待的事件为 `end`。 [hgemm_cublas.cu 第 116 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L116)

<a id="args-72d4794123bae2"></a> `launch_scope`：等待的事件为 `end_event`。 [launch.cuh 第 409 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L409)

<a id="args-7b94db9db5aab8"></a> `ncclCommEventCallback`：等待的事件为 `cb->event`。 [comm.h 第 828 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/comm.h#L828)

<a id="args-da54b01b99386a"></a> `parallel_for_scope`：等待的事件为 `end_event`。 [parallel_for_scope.cuh 第 581 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L581)

<a id="args-fb55fe9b798e11"></a> `payload_t`：等待的事件为 `stopEvent`。 [stream_ctx.cuh 第 520 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L520)

<a id="args-ec3e56904ae1d5"></a> `stream_task`：等待的事件为 `end_event`。 [stream_task.cuh 第 302 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L302)

<a id="args-89a740fbddf0a3"></a> `test_stream_resource`：等待的事件为 `event`。 [context_resource_test.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/context/context_resource_test.cu#L46)

<a id="args-c84550db3db630"></a> `timer`：等待的事件为 `end`。 [timer.h 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/timer.h#L52)

[返回cudaEventSynchronize 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
