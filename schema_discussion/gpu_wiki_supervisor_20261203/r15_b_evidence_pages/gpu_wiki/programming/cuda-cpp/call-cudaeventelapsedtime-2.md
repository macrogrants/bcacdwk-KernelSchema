# cudaEventElapsedTime · 调用时的参数与作用域（2）

取两个已记录事件之间的毫秒，须先确保结束事件已完成。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c0a9414b717b95"></a> `TestbedRunner`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [ada_fp8_gemm.cu 第 735 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L735)

<a id="args-99d4a7785b7589"></a> `alternate(ifdef __CUDA_ARCH__) else`：输出毫秒为 `&pointer_time`，起始事件为 `start`，结束事件为 `stop`。 [annotated_ptr_bench.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L93)

<a id="args-3ac812839a0d50"></a> `body`：输出毫秒为 `&elapsed`，起始事件为 `start`，结束事件为 `stop`。 [09-nbody-blocked.cu 第 277 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/09-nbody-blocked.cu#L277)

<a id="args-58d2fe85658323"></a> `ceBatch`：输出毫秒为 `&elapsedMs`，起始事件为 `event->startEvent`，结束事件为 `event->stopEvent`。 [profiler_plugin_ce.cc 第 165 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L165)

<a id="args-7c4faae85142d2"></a> `ceColl`：输出毫秒为 `&elapsedMs`，起始事件为 `event->startEvent`，结束事件为 `event->stopEvent`。 [profiler_plugin_ce.cc 第 69 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L69)

<a id="args-a229d3876bd570"></a> `ceSync`：输出毫秒为 `&elapsedMs`，起始事件为 `event->startEvent`，结束事件为 `event->stopEvent`。 [profiler_plugin_ce.cc 第 117 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L117)

<a id="args-905602c1ea53ff"></a> `cuda_kernel_scope`：输出毫秒为 `&milliseconds`，起始事件为 `start_event`，结束事件为 `end_event`。 [cuda_kernel_scope.cuh 第 397 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L397)

<a id="args-98235b31e4d96b"></a> `host_launch_scope`：输出毫秒为 `&milliseconds`，起始事件为 `start_event`，结束事件为 `end_event`。 [host_launch_scope.cuh 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L153)

<a id="args-31b04ea9623764"></a> `if CUTLASS_ENABLE_CUBLAS`：输出毫秒为 `&time`，起始事件为 `startEvent`，结束事件为 `stopEvent`。 [cublas_helpers.cu 第 599 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L599)

<a id="args-c48f7549e55684"></a> `ifndef NO_CUBLAS_HGEMM_BIN`：输出毫秒为 `&msec`，起始事件为 `start`，结束事件为 `end`。 [hgemm_cublas.cu 第 119 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L119)

<a id="args-b568f910c6d438"></a> `launch_scope`：输出毫秒为 `&milliseconds`，起始事件为 `start_event`，结束事件为 `end_event`。 [launch.cuh 第 412 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L412)

<a id="args-dacbd1171e0c4a"></a> `matrix`：输出毫秒为 `&milliseconds`，起始事件为 `startEvent`，结束事件为 `stopEvent`。 [07-potri.cu 第 1657 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/07-potri.cu#L1657)

<a id="args-9868cef0c5f4ee"></a> `matrix`：输出毫秒为 `&milliseconds_pdpotrf`，起始事件为 `startEvent_pdpotrf`，结束事件为 `stopEvent_pdpotrf`。 [07-cholesky.cpp 第 706 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/07-cholesky.cpp#L706)

<a id="args-822985fc6b3f49"></a> `parallel_for_scope`：输出毫秒为 `&milliseconds`，起始事件为 `start_event`，结束事件为 `end_event`。 [parallel_for_scope.cuh 第 584 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L584)

<a id="args-2010fae9ea134a"></a> `payload_t`：输出毫秒为 `&state.submission_time`，起始事件为 `startEvent`，结束事件为 `stopEvent`。 [stream_ctx.cuh 第 521 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L521)

<a id="args-3fd112b01d9416"></a> `stream_task`：输出毫秒为 `&milliseconds`，起始事件为 `start_event`，结束事件为 `end_event`。 [stream_task.cuh 第 305 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L305)

<a id="args-4c25e2cc233c3b"></a> `timer`：输出毫秒为 `&ms_elapsed`，起始事件为 `start`，结束事件为 `end`。 [timer.h 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/timer.h#L55)

[返回cudaEventElapsedTime 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
