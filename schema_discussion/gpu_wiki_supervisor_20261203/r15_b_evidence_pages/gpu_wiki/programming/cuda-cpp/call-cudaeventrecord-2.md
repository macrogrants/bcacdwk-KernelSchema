# cudaEventRecord · 调用时的参数与作用域（2）

计时／依赖事件排入指定流；时间位置在此前同流工作之后。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-82dd3cc5e414c3"></a> `NonFusedDualGemmRun`：事件为 `stop1`。 [dual_gemm_run.h 第 363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L363)

<a id="args-606233f07a530e"></a> `NonFusedDualGemmRun`：事件为 `stop2`。 [dual_gemm_run.h 第 370 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L370)

<a id="args-3147d0cc01c24a"></a> `Options`：事件为 `events[0]`。 [quaternion_gemm.cu 第 337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L337)

<a id="args-627262c589fb2c"></a> `Options`：事件为 `events[1]`。 [quaternion_gemm.cu 第 360 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L360)

<a id="args-f592f49b65a6ac"></a> `PairedBenchResult`：事件为 `combine_end[i]`，流（省略为默认流）为 `stream`。 [ep_bench.cu 第 1122 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1122)

<a id="args-ed9aef1f16c0d6"></a> `PairedBenchResult`：事件为 `combine_start[i]`，流（省略为默认流）为 `stream`。 [ep_bench.cu 第 1120 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1120)

<a id="args-7a29c328267d55"></a> `PairedBenchResult`：事件为 `dispatch_end[i]`，流（省略为默认流）为 `stream`。 [ep_bench.cu 第 1118 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1118)

<a id="args-ae9e174c106d98"></a> `PairedBenchResult`：事件为 `dispatch_start[i]`，流（省略为默认流）为 `stream`。 [ep_bench.cu 第 1116 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1116)

<a id="args-d8e0fa1753102c"></a> `PipelineTest`：事件为 `events[0]`。 [pipeline_tma_async.cu 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L218)

<a id="args-cbe7aaa0686a11"></a> `PipelineTest`：事件为 `events[1]`。 [pipeline_tma_async.cu 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L245)

<a id="args-9e42c07e860c59"></a> `Result`：事件为 `events[0]`。 [30_wgrad_split_k.cu 第 643 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L643)

<a id="args-fe2070a9bbf678"></a> `Result`：事件为 `events[1]`。 [30_wgrad_split_k.cu 第 656 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L656)

<a id="args-54d20ea849d35f"></a> `Runner`：事件为 `events[0]`。 [77_blackwell_mla.cu 第 592 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L592)

<a id="args-fd8a0a93bce4b7"></a> `Runner`：事件为 `events[1]`。 [77_blackwell_mla.cu 第 612 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L612)

<a id="args-dd7b4261b07a24"></a> `SwigluStepAdaptor`：事件为 `*(lora_params.memcpy_event_ptr)`，流（省略为默认流）为 `stream`。 [cutlass_fused_moe_kernels.cuh 第 3892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L3892)

<a id="args-7de86601b2e706"></a> `TestBed`：事件为 `end`。 [111_hopper_ssd.cu 第 487 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L487)

<a id="args-1b3396ca55a03b"></a> `TestBed`：事件为 `start`。 [111_hopper_ssd.cu 第 473 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L473)

<a id="args-dd1fc6e73c614e"></a> `Testbed`：事件为 `events[0]`。 [gemm_softmax.cu 第 614 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L614)

<a id="args-3ec142f194e456"></a> `Testbed`：事件为 `events[1]`。 [gemm_softmax.cu 第 631 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L631)

<a id="args-0f0b50fd390af6"></a> `TestbedAttention`：事件为 `events[0]`。 [fused_multihead_attention_fixed_seqlen.cu 第 931 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L931)

<a id="args-946f7f31dc609e"></a> `TestbedAttention`：事件为 `events[1]`。 [fused_multihead_attention_fixed_seqlen.cu 第 950 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L950)

<a id="args-5ded9c41e4eb8e"></a> `TestbedBatched`：事件为 `events[0]`。 [gemm_grouped.cu 第 1017 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1017)

<a id="args-e82d6b47baef8e"></a> `TestbedBatched`：事件为 `events[1]`。 [gemm_grouped.cu 第 1096 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1096)

<a id="args-ca235b6ddb5163"></a> `TestbedConventional`：事件为 `events[0]`。 [syr2k_grouped.cu 第 897 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L897)

<a id="args-a41fcdc97c0c24"></a> `TestbedConventional`：事件为 `events[1]`。 [syr2k_grouped.cu 第 972 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L972)

<a id="args-748e74bf53bbe6"></a> `TestbedGemmWithBroadcast`：事件为 `events[0]`。 [testbed_gemm_with_broadcast.h 第 525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L525)

<a id="args-49295f21a0f3d5"></a> `TestbedGemmWithBroadcast`：事件为 `events[1]`。 [testbed_gemm_with_broadcast.h 第 560 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L560)

<a id="args-2cfb215c422c2d"></a> `TestbedGemmWithReduction`：事件为 `events[0]`。 [testbed_gemm_with_reduction.h 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L498)

<a id="args-067c4e4eb54d17"></a> `TestbedGemmWithReduction`：事件为 `events[1]`。 [testbed_gemm_with_reduction.h 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L533)

<a id="args-8df836c5ee9387"></a> `TestbedGemvFp4SFDBase`：事件为 `events[0]`。 [91_fp4_gemv.cu 第 478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L478)

<a id="args-87d5a7401b5bea"></a> `TestbedGemvFp4SFDBase`：事件为 `events[1]`。 [91_fp4_gemv.cu 第 493 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L493)

<a id="args-39d780ffb5b84e"></a> `TestbedGrouped`：事件为 `events[0]`。 [gemm_grouped.cu 第 1343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1343)

<a id="args-50251a81cb62e7"></a> `TestbedGrouped`：事件为 `events[1]`。 [gemm_grouped.cu 第 1362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1362)

<a id="args-da6ccfb85584c3"></a> `TestbedPlanarComplex`：事件为 `events[0]`。 [planar_complex.cu 第 308 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L308)

<a id="args-b57605bea83456"></a> `TestbedPlanarComplex`：事件为 `events[1]`。 [planar_complex.cu 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L398)

<a id="args-7be1b224613eab"></a> `TestbedRunner`：事件为 `events[0]`。 [ada_fp8_gemm.cu 第 708 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L708)

<a id="args-14f16c0d11b748"></a> `TestbedRunner`：事件为 `events[1]`。 [ada_fp8_gemm.cu 第 720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L720)

<a id="args-b359b4263e715d"></a> `TotalBytes`：事件为 `search_key.ready_event`，流（省略为默认流）为 `search_key.associated_stream`。 [util_allocator.cuh 第 741 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_allocator.cuh#L741)

<a id="args-a45b1fe5422ff0"></a> `alternate(ifdef __CUDA_ARCH__) else`：事件为 `start`。 [annotated_ptr_bench.pass.cpp 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L89)

<a id="args-f9a6f7f6c0fa00"></a> `alternate(ifdef __CUDA_ARCH__) else`：事件为 `stop`。 [annotated_ptr_bench.pass.cpp 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L91)

<a id="args-fa9f04d550f4be"></a> `body`：事件为 `start`，流（省略为默认流）为 `ctx.fence()`。 [09-nbody-blocked.cu 第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/09-nbody-blocked.cu#L186)

<a id="args-a056798644ec91"></a> `body`：事件为 `stop`，流（省略为默认流）为 `ctx.fence()`。 [09-nbody-blocked.cu 第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/09-nbody-blocked.cu#L272)

<a id="args-63241b569445fe"></a> `ceBatch`：事件为 `event->startEvent`，流（省略为默认流）为 `event->stream`。 [profiler_plugin_ce.cc 第 543 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L543)

<a id="args-6e081d9b5d6afc"></a> `ceBatch`：事件为 `event->stopEvent`，流（省略为默认流）为 `event->stream`。 [profiler_plugin_ce.cc 第 563 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L563)

<a id="args-49d2910a15e233"></a> `ceColl`：事件为 `event->startEvent`，流（省略为默认流）为 `event->stream`。 [profiler_plugin_ce.cc 第 405 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L405)

<a id="args-d57dc48cf6674e"></a> `ceColl`：事件为 `event->stopEvent`，流（省略为默认流）为 `event->stream`。 [profiler_plugin_ce.cc 第 425 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L425)

<a id="args-0e730477b80ee5"></a> `ceSync`：事件为 `event->startEvent`，流（省略为默认流）为 `event->stream`。 [profiler_plugin_ce.cc 第 474 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L474)

<a id="args-64f135fc6772d4"></a> `ceSync`：事件为 `event->stopEvent`，流（省略为默认流）为 `event->stream`。 [profiler_plugin_ce.cc 第 494 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L494)

<a id="args-2b694e1c1df267"></a> `cuda_kernel_scope`：事件为 `end_event`，流（省略为默认流）为 `t.get_stream()`。 [cuda_kernel_scope.cuh 第 393 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L393)

<a id="args-91c95b408e192e"></a> `cuda_kernel_scope`：事件为 `start_event`，流（省略为默认流）为 `t.get_stream()`。 [cuda_kernel_scope.cuh 第 371 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L371)

<a id="args-55886679afb96b"></a> `host_launch_scope`：事件为 `end_event`，流（省略为默认流）为 `t.get_stream()`。 [host_launch_scope.cuh 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L149)

<a id="args-4078cb73f2dac7"></a> `host_launch_scope`：事件为 `start_event`，流（省略为默认流）为 `t.get_stream()`。 [host_launch_scope.cuh 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L138)

<a id="args-93959a19f03d67"></a> `if CUTLASS_ENABLE_CUBLAS`：事件为 `startEvent`，流（省略为默认流）为 `stream`。 [cublas_helpers.cu 第 571 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L571)

<a id="args-b4d7f65c8be9b8"></a> `if CUTLASS_ENABLE_CUBLAS`：事件为 `stopEvent`，流（省略为默认流）为 `stream`。 [cublas_helpers.cu 第 597 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L597)

<a id="args-f7344b84884036"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：事件为 `start_event`，流（省略为默认流）为 `stream`。 [nvshmem_worker.cpp 第 198 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L198)

<a id="args-342dc323a9d535"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：事件为 `stop_event`，流（省略为默认流）为 `stream`。 [nvshmem_worker.cpp 第 202 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L202)

<a id="args-8cee448d47da7a"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：事件为 `end`。 [hgemm_cublas.cu 第 114 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L114)

<a id="args-506adbd387acc3"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：事件为 `start`。 [hgemm_cublas.cu 第 108 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L108)

<a id="args-fd6edd31ccc169"></a> `launch_scope`：事件为 `end_event`，流（省略为默认流）为 `t.get_stream()`。 [launch.cuh 第 408 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L408)

<a id="args-44487386484ab1"></a> `launch_scope`：事件为 `start_event`，流（省略为默认流）为 `t.get_stream()`。 [launch.cuh 第 372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L372)

<a id="args-1095b7540ea646"></a> `matrix`：事件为 `startEvent`，流（省略为默认流）为 `ctx.fence()`。 [07-potri.cu 第 1523 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/07-potri.cu#L1523)

<a id="args-c7bb63d580caaf"></a> `matrix`：事件为 `startEvent_pdpotrf`，流（省略为默认流）为 `ctx.fence()`。 [07-cholesky.cpp 第 681 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/07-cholesky.cpp#L681)

<a id="args-e05ba4eb040c3a"></a> `matrix`：事件为 `stopEvent`，流（省略为默认流）为 `ctx.fence()`。 [07-potri.cu 第 1616 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/07-potri.cu#L1616)

<a id="args-4e78163eab4480"></a> `matrix`：事件为 `stopEvent_pdpotrf`，流（省略为默认流）为 `ctx.fence()`。 [07-cholesky.cpp 第 685 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/07-cholesky.cpp#L685)

<a id="args-11d836c3907f4f"></a> `ncclCudaGraph`：事件为 `ss->serialEvent`，流（省略为默认流）为 `ss->liveStream`。 [strongstream.cc 第 281 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L281)

[返回cudaEventRecord 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
