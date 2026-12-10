# cudaMemcpyAsync · 调用时的参数与作用域（2）

将拷贝排入实际 stream，消费或复用前建立所需依赖；主机范围重叠另受内存类型限制。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-889b61af956d46"></a> `ncclSegmentWindow`：目标为 `winDev`，源为 `winDevHost`，字节为 `sizeof(struct ncclWindow_vidmem)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [dev_runtime.cc 第 891 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L891)

<a id="args-92521fc7db8708"></a> `ncclTaskRma`：目标为 `peerAck`，源为 `ceCtx->signalConstOneDev`，字节为 `sizeof(uint64_t)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [rma_ce.cc 第 306 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_ce.cc#L306)

<a id="args-bad1f7b0e59fe2"></a> `ncclTaskRma`：目标为 `peerBuff`，源为 `task->srcBuff`，字节为 `bytes`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [rma_ce.cc 第 207 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_ce.cc#L207)

<a id="args-89b44c1593b2e5"></a> `ncclTaskRma`：目标为 `peerGraphSignal`，源为 `ceCtx->signalConstOneDev`，字节为 `sizeof(uint64_t)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [rma_ce.cc 第 226 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_ce.cc#L226)

<a id="args-31fa763db9aca6"></a> `ncclTaskRma`：目标为 `peerSignal`，源为 `ceCtx->signalOpSeqsDev`，字节为 `sizeof(uint64_t)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [rma_ce.cc 第 221 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_ce.cc#L221)

<a id="args-b324559533692e"></a> `p2pShmProxyInfo`：目标为 `resources->recvFifo+buffSlot*stepSize`，源为 `resources->ceDevBuff+buffSlot*stepSize`，字节为 `size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `resources->stream`。 [p2p.cc 第 833 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L833)

<a id="args-2470f5b26a2e42"></a> `scalar`：目标为 `dst.data_handle()`，源为 `src.data_handle()`，字节为 `sizeof(double)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [scalar_div.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/scalar_div.cu#L68)

<a id="args-a12874da95f765"></a> `scalar`：目标为 `dthis.data_handle()`，源为 `da.data_handle()`，字节为 `sizeof(double)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [cg_dense_2D.cu 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L178)

<a id="args-9b71a799e8f0e0"></a> `scalar_stream_interface`：目标为 `(void*) dst_instance.addr`，源为 `(void*) src_instance.addr`，字节为 `sz`，方向为 `kind`，stream为 `stream`。 [scalar_interface.cuh 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/scalar_interface.cuh#L134)

<a id="args-f6ea7da31cfdf6"></a> `shmProxyInfo`：目标为 `resources->devFifo+buffSlot*stepSize`，源为 `resources->shmFifo+buffSlot*stepSize`，字节为 `size`，方向为 `cudaMemcpyHostToDevice`，stream为 `resources->stream`。 [shm.cc 第 434 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L434)

<a id="args-ccf098c31ea860"></a> `shmProxyInfo`：目标为 `resources->shmFifo+buffSlot*stepSize`，源为 `resources->devFifo+buffSlot*stepSize`，字节为 `size`，方向为 `cudaMemcpyDeviceToHost`，stream为 `resources->stream`。 [shm.cc 第 375 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L375)

<a id="args-4c82beedc993e4"></a> `slice_stream_interface`：目标为 `dst_ptr`，源为 `src_ptr`，字节为 `b.extent(0) * sizeof(T)`，方向为 `kind`，stream为 `s`。 [slice.cuh 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice.cuh#L240)

<a id="args-83b44005e9f156"></a> `slice_stream_interface`：目标为 `dst_ptr`，源为 `src_ptr`，字节为 `b.size() * sizeof(T)`，方向为 `kind`，stream为 `s`。 [slice.cuh 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice.cuh#L259)

<a id="args-2b30d982c1d791"></a> `slice_stream_interface`：目标为 `dst_ptr`，源为 `src_ptr`，字节为 `sizeof(T)`，方向为 `kind`，stream为 `s`。 [slice.cuh 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice.cuh#L236)

<a id="args-dc3d2684565629"></a> `unified_task`：目标为 `&b(0)`，源为 `&a(0)`，字节为 `sizeof(int)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `s`。 [context.cuh 第 1350 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/context.cuh#L1350)

<a id="args-da961e91c487e2"></a> `uploadWork_cleanup_t`：目标为 `fifoBufDev`，源为 `fifoBufHost`，字节为 `workBytes`，方向为 `cudaMemcpyDefault`，stream为 `deviceStream`。 [enqueue.cc 第 1304 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1304)

<a id="args-93d037ffdcb71f"></a> `vector`：目标为 `dthis.data_handle()`，源为 `da.data_handle()`，字节为 `bs * sizeof(double)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [cg_dense_2D.cu 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L101)

[返回cudaMemcpyAsync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
