# cudaEventRecord · 调用时的参数与作用域（3）

计时／依赖事件排入指定流；时间位置在此前同流工作之后。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-40cc2457d183f5"></a> `ncclKernelPlan`：事件为 `comm->sharedRes->scratchEvent`，流（省略为默认流）为 `l->stream`。 [enqueue.cc 第 1617 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1617)

<a id="args-35950df5b6fe91"></a> `ncclKernelPlanner`：事件为 `finishedEvent`，流（省略为默认流）为 `launchStream`。 [enqueue.cc 第 1819 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1819)

<a id="args-6c07545f159a36"></a> `ncclStrongStreamCapture`：事件为 `scratch`，流（省略为默认流）为 `graph.origin`。 [strongstream.cc 第 232 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L232)

<a id="args-0e545190d7f2c8"></a> `ncclStrongStreamCapture`：事件为 `scratchEvent`，流（省略为默认流）为 `b`。 [strongstream.cc 第 357 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L357)

<a id="args-0ffb3a6adbacaf"></a> `ncclStrongStreamCapture`：事件为 `ss->serialEvent`，流（省略为默认流）为 `ss->liveStream`。 [strongstream.cc 第 242 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L242)

<a id="args-91df53ede4c784"></a> `p2pShmProxyInfo`：事件为 `resources->events[buffSlot]`，流（省略为默认流）为 `resources->stream`。 [p2p.cc 第 834 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L834)

<a id="args-407c29e5b409cf"></a> `parallel_for_scope`：事件为 `end_event`，流（省略为默认流）为 `t.get_stream()`。 [parallel_for_scope.cuh 第 580 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L580)

<a id="args-d4d619eb48972c"></a> `parallel_for_scope`：事件为 `start_event`，流（省略为默认流）为 `t.get_stream()`。 [parallel_for_scope.cuh 第 609 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L609)

<a id="args-4a52b67fca3126"></a> `payload_t`：事件为 `startEvent`，流（省略为默认流）为 `fence()`。 [stream_ctx.cuh 第 507 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L507)

<a id="args-e08202878042d4"></a> `payload_t`：事件为 `stopEvent`，流（省略为默认流）为 `fence()`。 [stream_ctx.cuh 第 519 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L519)

<a id="args-2d7b06cd898931"></a> `shmProxyInfo`：事件为 `resources->events[buffSlot]`，流（省略为默认流）为 `resources->stream`。 [shm.cc 第 376 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L376)

<a id="args-c9aacfc4667d75"></a> `stream_and_event`：事件为 `cudaEvent`，流（省略为默认流）为 `dstream.stream`。 [event_types.cuh 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/internal/event_types.cuh#L134)

<a id="args-b881363d780f4a"></a> `stream_and_event`：事件为 `sync_event`，流（省略为默认流）为 `s2`。 [event_types.cuh 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/internal/event_types.cuh#L110)

<a id="args-16292faaa68130"></a> `stream_task`：事件为 `end_event`，流（省略为默认流）为 `get_stream()`。 [stream_task.cuh 第 301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L301)

<a id="args-ba31f11dab6cde"></a> `stream_task`：事件为 `start_event`，流（省略为默认流）为 `get_stream()`。 [stream_task.cuh 第 292 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L292)

<a id="args-06520e74746a05"></a> `stream_task`：事件为 `sync_event`，流（省略为默认流）为 `streams[0].stream`。 [stream_task.cuh 第 419 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L419)

<a id="args-267058a7fc3140"></a> `test_stream_resource`：事件为 `event`，流（省略为默认流）为 `stream`。 [context_resource_test.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/context/context_resource_test.cu#L45)

<a id="args-f6ff0db1256b6b"></a> `timer`：事件为 `end`，流（省略为默认流）为 `0`。 [timer.h 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/timer.h#L51)

<a id="args-88d169195f42f6"></a> `timer`：事件为 `start`，流（省略为默认流）为 `0`。 [timer.h 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/timer.h#L46)

<a id="args-4dc3dd37c3c1cb"></a> `uploadWork_cleanup_t`：事件为 `memcpyDone`，流（省略为默认流）为 `deviceStream`。 [enqueue.cc 第 1307 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1307)

[返回cudaEventRecord 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
