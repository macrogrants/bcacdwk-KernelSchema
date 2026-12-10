# cudaEventCreate · 调用时的参数与作用域（2）

创建可记录的 CUDA 事件；单独创建不启动或结束计时。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-827d0fae745c80"></a> `Runner`：事件句柄地址为 `&event`。 [77_blackwell_mla.cu 第 584 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L584)

<a id="args-875fc31e29fbad"></a> `TestBed`：事件句柄地址为 `&end`。 [111_hopper_ssd.cu 第 460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L460)

<a id="args-23c253ebfe171f"></a> `TestBed`：事件句柄地址为 `&start`。 [111_hopper_ssd.cu 第 459 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L459)

<a id="args-5ba26ef8b47f5b"></a> `Testbed`：事件句柄地址为 `&event`。 [gemm_permute.cu 第 737 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L737)

<a id="args-24412d8fc736ee"></a> `Testbed`：事件句柄地址为 `&evt`。 [gemm_softmax.cu 第 607 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L607)

<a id="args-ed850eb63d876c"></a> `TestbedAttention`：事件句柄地址为 `&event`。 [fused_multihead_attention_fixed_seqlen.cu 第 923 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L923)

<a id="args-df023437bf503c"></a> `TestbedBatched`：事件句柄地址为 `&event`。 [gemm_grouped.cu 第 998 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L998)

<a id="args-38e8bf20cce470"></a> `TestbedConventional`：事件句柄地址为 `&event`。 [syr2k_grouped.cu 第 878 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L878)

<a id="args-76acc4c33514b8"></a> `TestbedGemmWithBroadcast`：事件句柄地址为 `&event`。 [testbed_gemm_with_broadcast.h 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L508)

<a id="args-7f91caaf1a7521"></a> `TestbedGemmWithReduction`：事件句柄地址为 `&event`。 [testbed_gemm_with_reduction.h 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L481)

<a id="args-5971793886581e"></a> `TestbedGemvFp4SFDBase`：事件句柄地址为 `&evt`。 [91_fp4_gemv.cu 第 464 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L464)

<a id="args-38abf416391ebb"></a> `TestbedGrouped`：事件句柄地址为 `&event`。 [gemm_grouped.cu 第 1335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1335)

<a id="args-d1784852cafef6"></a> `TestbedPlanarComplex`：事件句柄地址为 `&event`。 [planar_complex.cu 第 300 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L300)

<a id="args-6edf713d77d998"></a> `TestbedRunner`：事件句柄地址为 `&event`。 [ada_fp8_gemm.cu 第 700 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L700)

<a id="args-a780206e724a98"></a> `__align__`：事件句柄地址为 `&start`。 [notes-v2.cu 第 3401 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3401)

<a id="args-8145af6c53b9ce"></a> `__align__`：事件句柄地址为 `&stop`。 [notes-v2.cu 第 3402 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3402)

<a id="args-e9ce7eab33da4b"></a> `alternate(ifdef __CUDA_ARCH__) else`：事件句柄地址为 `&start`。 [annotated_ptr_bench.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L87)

<a id="args-30101d9a03e1d3"></a> `alternate(ifdef __CUDA_ARCH__) else`：事件句柄地址为 `&stop`。 [annotated_ptr_bench.pass.cpp 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L88)

<a id="args-8bfdcc2eb85cef"></a> `body`：事件句柄地址为 `&start`。 [09-nbody-blocked.cu 第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/09-nbody-blocked.cu#L185)

<a id="args-f0a0d97b08ce7c"></a> `body`：事件句柄地址为 `&stop`。 [09-nbody-blocked.cu 第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/09-nbody-blocked.cu#L271)

<a id="args-4169eefdcdb9a8"></a> `ceBatch`：事件句柄地址为 `&event->startEvent`，`0`。 [profiler_plugin_ce.cc 第 535 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L535)

<a id="args-2e93f3acfa445e"></a> `ceBatch`：事件句柄地址为 `&event->stopEvent`，`0`。 [profiler_plugin_ce.cc 第 536 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L536)

<a id="args-86a8107f02cb89"></a> `ceColl`：事件句柄地址为 `&event->startEvent`，`0`。 [profiler_plugin_ce.cc 第 397 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L397)

<a id="args-8ce5b4896bdda2"></a> `ceColl`：事件句柄地址为 `&event->stopEvent`，`0`。 [profiler_plugin_ce.cc 第 398 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L398)

<a id="args-5c8d701a67c84a"></a> `ceSync`：事件句柄地址为 `&event->startEvent`，`0`。 [profiler_plugin_ce.cc 第 466 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L466)

<a id="args-24b0573bb71f11"></a> `ceSync`：事件句柄地址为 `&event->stopEvent`，`0`。 [profiler_plugin_ce.cc 第 467 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L467)

<a id="args-4747b64fe52fd4"></a> `cuda_kernel_scope`：事件句柄地址为 `&end_event`。 [cuda_kernel_scope.cuh 第 370 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L370)

<a id="args-8ea32374f80329"></a> `cuda_kernel_scope`：事件句柄地址为 `&start_event`。 [cuda_kernel_scope.cuh 第 369 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L369)

<a id="args-a4d204348aa45b"></a> `host_launch_scope`：事件句柄地址为 `&end_event`。 [host_launch_scope.cuh 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L137)

<a id="args-54dcdfa7e265a5"></a> `host_launch_scope`：事件句柄地址为 `&start_event`。 [host_launch_scope.cuh 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L136)

<a id="args-359ab2aa03d2f3"></a> `if CUTLASS_ENABLE_CUBLAS`：事件句柄地址为 `&startEvent`。 [cublas_helpers.cu 第 563 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L563)

<a id="args-3b74dcdc523ba4"></a> `if CUTLASS_ENABLE_CUBLAS`：事件句柄地址为 `&stopEvent`。 [cublas_helpers.cu 第 564 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L564)

<a id="args-61e7a4cd44fbef"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：事件句柄地址为 `&start_event`。 [nvshmem_worker.cpp 第 178 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L178)

<a id="args-2edb96d3f70177"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：事件句柄地址为 `&stop_event`。 [nvshmem_worker.cpp 第 179 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L179)

<a id="args-faad93645a86df"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：事件句柄地址为 `&end`。 [hgemm_cublas.cu 第 107 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L107)

<a id="args-9b0d9951a016a7"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：事件句柄地址为 `&start`。 [hgemm_cublas.cu 第 106 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L106)

<a id="args-073cfc19e5f56b"></a> `launch_scope`：事件句柄地址为 `&end_event`。 [launch.cuh 第 371 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L371)

<a id="args-28130b0fca0939"></a> `launch_scope`：事件句柄地址为 `&start_event`。 [launch.cuh 第 370 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L370)

<a id="args-6a6808ce7bdab4"></a> `matrix`：事件句柄地址为 `&startEvent`。 [07-potri.cu 第 1521 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/07-potri.cu#L1521)

<a id="args-ae3e16b0dffcb4"></a> `matrix`：事件句柄地址为 `&startEvent_pdpotrf`。 [07-cholesky.cpp 第 678 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/07-cholesky.cpp#L678)

<a id="args-0df6bdd1fc0053"></a> `matrix`：事件句柄地址为 `&stopEvent`。 [07-potri.cu 第 1522 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/07-potri.cu#L1522)

<a id="args-e82cc8dfd7fa24"></a> `matrix`：事件句柄地址为 `&stopEvent_pdpotrf`。 [07-cholesky.cpp 第 679 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/07-cholesky.cpp#L679)

<a id="args-6fb998d1d00704"></a> `p2pShmProxyInfo`：事件句柄地址为 `proxyInfo->events+i`。 [p2p.cc 第 721 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L721)

<a id="args-89989298e4d0d2"></a> `parallel_for_scope`：事件句柄地址为 `&end_event`。 [parallel_for_scope.cuh 第 608 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L608)

<a id="args-eca6a1f36671c9"></a> `parallel_for_scope`：事件句柄地址为 `&start_event`。 [parallel_for_scope.cuh 第 607 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L607)

<a id="args-034a6daa890ef2"></a> `payload_t`：事件句柄地址为 `&startEvent`。 [stream_ctx.cuh 第 505 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L505)

<a id="args-0a6922921ebbbc"></a> `payload_t`：事件句柄地址为 `&stopEvent`。 [stream_ctx.cuh 第 506 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L506)

<a id="args-b2a7a029bf54da"></a> `shmProxyInfo`：事件句柄地址为 `proxyInfo->events+i`。 [shm.cc 第 263 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L263)

<a id="args-31c5f7e83204ba"></a> `stream_task`：事件句柄地址为 `&end_event`。 [stream_task.cuh 第 291 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L291)

<a id="args-a2cd75e13f2d75"></a> `stream_task`：事件句柄地址为 `&start_event`。 [stream_task.cuh 第 290 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L290)

<a id="args-3a33ec5cc0691d"></a> `test_stream_resource`：事件句柄地址为 `&event`。 [context_resource_test.cu 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/context/context_resource_test.cu#L44)

<a id="args-8366a75280d6df"></a> `timer`：事件句柄地址为 `&end`。 [timer.h 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/timer.h#L34)

<a id="args-3050f8616107fb"></a> `timer`：事件句柄地址为 `&start`。 [timer.h 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/timer.h#L33)

[返回cudaEventCreate 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
