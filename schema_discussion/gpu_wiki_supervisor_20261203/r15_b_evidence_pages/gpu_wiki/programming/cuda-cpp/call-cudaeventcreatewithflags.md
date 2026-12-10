# cudaEventCreateWithFlags · 调用时的参数与作用域

创建带属性的事件；DisableTiming 事件可用于依赖但不可计算经过的时间。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1c0229dd0bfbf7"></a> `KernelFinishCallback`：事件句柄地址为 `&comm->sharedRes->scratchEvent`，属性为 `cudaEventDisableTiming`。 [enqueue.cc 第 1830 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1830)

<a id="args-ccdea988bce1e5"></a> `TotalBytes`：事件句柄地址为 `&search_key.ready_event`，属性为 `cudaEventDisableTiming`。 [util_allocator.cuh 第 587 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_allocator.cuh#L587)

<a id="args-9c630c5ebe1563"></a> `ceBatch`：事件句柄地址为 `&event->startEvent`，属性为 `cudaEventDisableTiming`。 [profiler_plugin_ce.cc 第 538 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L538)

<a id="args-ad30331c013a7f"></a> `ceBatch`：事件句柄地址为 `&event->stopEvent`，属性为 `cudaEventDisableTiming`。 [profiler_plugin_ce.cc 第 539 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L539)

<a id="args-0fd8a1f0d8586b"></a> `ceColl`：事件句柄地址为 `&event->startEvent`，属性为 `cudaEventDisableTiming`。 [profiler_plugin_ce.cc 第 400 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L400)

<a id="args-638c3ae551fcf7"></a> `ceColl`：事件句柄地址为 `&event->stopEvent`，属性为 `cudaEventDisableTiming`。 [profiler_plugin_ce.cc 第 401 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L401)

<a id="args-7a654be4b0f70b"></a> `ceSync`：事件句柄地址为 `&event->startEvent`，属性为 `cudaEventDisableTiming`。 [profiler_plugin_ce.cc 第 469 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L469)

<a id="args-666af5dc5c7ed6"></a> `ceSync`：事件句柄地址为 `&event->stopEvent`，属性为 `cudaEventDisableTiming`。 [profiler_plugin_ce.cc 第 470 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/example/profiler_plugin_ce.cc#L470)

<a id="args-b59c544953cd6a"></a> `ncclCudaGraph`：事件句柄地址为 `&ss->serialEvent`，属性为 `cudaEventDisableTiming`。 [strongstream.cc 第 139 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L139)

<a id="args-a0895087358035"></a> `ncclRmaCeCtx`：事件句柄地址为 `&comm->rmaState.rmaCeState.ceEvent`，属性为 `cudaEventDisableTiming`。 [rma_ce.cc 第 87 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_ce.cc#L87)

<a id="args-ef5ac83dca7862"></a> `ncclSharedResources`：事件句柄地址为 `&sharedRes->launchEvent`，属性为 `cudaEventDisableTiming`。 [init.cc 第 468 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L468)

<a id="args-d1586488fb69e1"></a> `ncclSharedResources`：事件句柄地址为 `&sharedRes->scratchEvent`，属性为 `cudaEventDisableTiming`。 [init.cc 第 469 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L469)

<a id="args-2c72e1f3bd6ecd"></a> `ncclStrongStreamCapture`：事件句柄地址为 `&scratch`，属性为 `cudaEventDisableTiming`。 [strongstream.cc 第 231 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L231)

<a id="args-1e9ca80ba2290a"></a> `stream_and_event`：事件句柄地址为 `&cudaEvent`，属性为 `cudaEventDisableTiming`。 [event_types.cuh 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/internal/event_types.cuh#L131)

<a id="args-2f0934014247e2"></a> `stream_and_event`：事件句柄地址为 `&sync_event`，属性为 `cudaEventDisableTiming`。 [event_types.cuh 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/internal/event_types.cuh#L109)

<a id="args-82b9ea918eed14"></a> `stream_task`：事件句柄地址为 `&sync_event`，属性为 `cudaEventDisableTiming`。 [stream_task.cuh 第 417 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L417)

<a id="args-bd899da16d84f9"></a> `uploadWork_cleanup_t`：事件句柄地址为 `&memcpyDone`，属性为 `cudaEventDisableTiming`。 [enqueue.cc 第 1306 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1306)

[返回cudaEventCreateWithFlags 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
