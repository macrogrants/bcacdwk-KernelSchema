# PORTABLE · 读具名调用的输入（27）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-27d31099f072ff"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `0`。 [07-cholesky-unified.cu 第 386 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L386)

<a id="read-589400b9117b7d"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `0`。 [07-cholesky-unified.cu 第 409 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L409)

<a id="read-c6b06ff81c6546"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `0`。 [07-cholesky-unified.cu 第 489 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L489)

<a id="read-6eeb7ec8e2360f"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `0`。 [07-cholesky-unified.cu 第 621 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L621)

<a id="read-0282d65e24564c"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(B.mt - k - 1, B.mt - 1 - m)`。 [07-cholesky-unified.cu 第 475 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L475)

<a id="read-d444abe713376e"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(B.mt - k - 1, B.mt - k - 1)`。 [07-cholesky-unified.cu 第 468 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L468)

<a id="read-8230271bc0abd4"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(K, K)`。 [07-cholesky-unified.cu 第 391 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L391)

<a id="read-04ef4417f8607f"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(k, k)`。 [07-cholesky-unified.cu 第 445 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L445)

<a id="read-fbe7aeeac6a4ba"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(m, k)`。 [07-cholesky-unified.cu 第 452 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L452)

<a id="read-e0dc9e994f4180"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(row, K)`。 [07-cholesky-unified.cu 第 396 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L396)

<a id="read-6bc3590d37dba3"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(row, col)`。 [07-cholesky-unified.cu 第 401 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L401)

<a id="read-de3d12feaeca3b"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `A.get_preferred_devid(row, row)`。 [07-cholesky-unified.cu 第 405 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L405)

<a id="read-7d436c949b40d5"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `current_dev`。 [machine.cuh 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L113)

<a id="read-ba4f1ffe016ec7"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `d`。 [strassen.cu 第 476 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L476)

<a id="read-ffc107db2c63e8"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `d`。 [machine.cuh 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L74)

<a id="read-016d9da3031073"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `dev_id`。 [async_resources_handle.cuh 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_resources_handle.cuh#L143)

<a id="read-e46d93a6a6f7ed"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `old_dev_id`。 [async_resources_handle.cuh 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_resources_handle.cuh#L151)

<a id="read-cf5671a5c2fa58"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&result.stream`。 [async_resources_handle.cuh 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_resources_handle.cuh#L133)

<a id="read-069ad9a76dc6f8"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&result.stream`。 [async_resources_handle.cuh 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_resources_handle.cuh#L147)

<a id="read-593deae0f8ad87"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&stream`。 [stream_ref.wait.pass.cpp 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.wait.pass.cpp#L50)

<a id="read-d8aef2791ada35"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&stream`。 [cuda_stream_place.cu 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L37)

<a id="read-2707f0417a1aa1"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&stream`。 [stream_ref.sync.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.sync.pass.cpp#L48)

<a id="read-ddc4f4918d18fe"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&stream`。 [stream_ref.is_done.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L41)

<a id="read-62dd3037eb4944"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&stream`。 [stream_ref.ready.pass.cpp 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.ready.pass.cpp#L39)

<a id="read-ca377419997861"></a> `cudaStreamCreate`。创建 CUDA 流供后续提交。实际传入 `&stream`。 [multiple_graph_ctx.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/multiple_graph_ctx.cu#L50)

<a id="read-f71e22b07f8bfc"></a> `cudaStreamDestroy`。回收已创建的流句柄。实际传入 `e.stream`。 [async_resources_handle.cuh 第 372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_resources_handle.cuh#L372)

<a id="read-999db853534b74"></a> `cudaStreamDestroy`。回收已创建的流句柄。实际传入 `stream`。 [stream_ref.wait.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.wait.pass.cpp#L56)

<a id="read-f36a7a11a8157d"></a> `cudaStreamDestroy`。回收已创建的流句柄。实际传入 `stream`。 [cuda_stream_place.cu 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L88)

<a id="read-ba21d70d108335"></a> `cudaStreamDestroy`。回收已创建的流句柄。实际传入 `stream`。 [stream_ref.sync.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.sync.pass.cpp#L54)

<a id="read-813d6dff2b2581"></a> `cudaStreamDestroy`。回收已创建的流句柄。实际传入 `stream`。 [stream_ref.is_done.pass.cpp 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L44)

<a id="read-e45359e231c220"></a> `cudaStreamDestroy`。回收已创建的流句柄。实际传入 `stream`。 [stream_ref.ready.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.ready.pass.cpp#L42)

<a id="read-9fdf545ea8b8bc"></a> `cudaStreamWaitEvent`。在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `ceStream, ceEvent, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `stream, ceEvent, 0`。 [rma.cc 第 36 行等 4 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma.cc#L36)

<a id="read-e7353ccf049b9a"></a> `cudaStreamWaitEvent`。在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `launchStream, comm->sharedRes->scratchEvent, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `l->stream, finishedEvent, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `launchOrder, implicitOrder == ncclImplicitOrderLaunch ? comm->sharedRes->launchEvent : finishedEvent`。 [enqueue.cc 第 1618 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1618)

<a id="read-8a57405dc7ea6b"></a> `cudaStreamWaitEvent`。在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `s1, sync_event, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `dstream.stream, from.cudaEvent, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `dstream.stream, se->get_cuda_event(), 0`。 [event_types.cuh 第 113 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/internal/event_types.cuh#L113)

<a id="read-6c8773fdca2ad3"></a> `cudaStreamWaitEvent`。在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `ss->liveStream, ss->serialEvent, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `cap->captureStream, scratch, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `cap->captureStream, ss->serialEvent, cudaEventWaitExternal`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `a, scratchEvent, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `s, e, 0`。 在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `tmp, e, 0`。 [strongstream.cc 第 175 行等 7 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L175)

<a id="read-5a7ef8043672cc"></a> `cudaStreamWaitEvent`。在目标流建立对事件的依赖，主机无需等待整个设备。实际传入 `streams[i].stream, sync_event, 0`。 [stream_task.cuh 第 424 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_task.cuh#L424)

<a id="read-f03ae2e7e734cf"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [reduction_operation.py 第 180 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L180)

<a id="read-9bd3458877b337"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [profiler.py 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/utils/profiler.py#L86)

<a id="read-a1a8ffd94c34b5"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [reduction_operation.py 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L183)

<a id="read-5c7aa27142afbd"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [gemm_operation.py 第 858 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L858)

<a id="read-9a33427145a003"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [reduction_operation.py 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L183)

<a id="read-d9eddf389a5bb0"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [gemm_operation.py 第 858 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L858)

<a id="read-ed86d94b8cd9d4"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [profiler.py 第 75 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/utils/profiler.py#L75)

<a id="read-bf65eaffc7b28f"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [profiler.py 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/utils/profiler.py#L86)

<a id="read-627b4ede5c21ef"></a> `cudart.cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [gemm_operation.py 第 853 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L853)

<a id="read-f3d54c82e7c240"></a> `cute.recast_ptr`。按目标元素及空间重新解释指针。实际传入 `res.iterator, dtype=cute.Int64`。 [ptx_umma_ext.py 第 232 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L232)

<a id="read-5f9e9b753722bb"></a> `cute.recast_ptr`。按目标元素及空间重新解释指针。实际传入 `self.desc.iterator, dtype=cute.Int64`。 [ptx_umma_ext.py 第 220 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L220)

<a id="read-fbb8dd441530ea"></a> `cute::SM90_TMA_LOAD_2D::copy`。按原输入范围次序搬到目标起点。实际传入 `desc_ptr, barrier_ptr, cache_hint, smem_ptr, crd_0, crd_1`。 [tma_utils.cuh 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/tma_utils.cuh#L121)

<a id="read-9f10f1282349d6"></a> `cute::SM90_TMA_LOAD_MULTICAST_2D::copy`。按原输入范围次序搬到目标起点。实际传入 `desc_ptr, barrier_ptr, (1 << kNumTMAMulticast) - 1, cache_hint, smem_ptr, crd_0, crd_1`。 [tma_utils.cuh 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/tma_utils.cuh#L123)

<a id="read-dbd4a93e2dccc6"></a> `cute::cluster_arrive_relaxed`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。本调用没有显式数据实参。 [barrier.cuh 第 17 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/comm/barrier.cuh#L17)

<a id="read-2087a5b8acb7a0"></a> `cute::cluster_wait`。等待与本 cluster barrier 对应的到达。本调用没有显式数据实参。 [barrier.cuh 第 18 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/comm/barrier.cuh#L18)

<a id="read-bf1531ffc5e759"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `iters`。 [example_iket_trace.py 第 27 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/examples/example_iket_trace.py#L27)

<a id="read-41d6854f293444"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `num_seqs, unroll=1`。 [varlen_helper.py 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L89)

<a id="read-516e55118bde77"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L110)

<a id="read-11ed3526bbf100"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L128)

<a id="read-dd2f882f0973db"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L147)

<a id="read-f335994dd26b30"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L164)

<a id="read-fdd5a2a3c8b39a"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L172)

<a id="read-5dbddd3399bedb"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L180)

<a id="read-f9a18bdbe23160"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L201)

<a id="read-47e11c76110131"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L219)

<a id="read-01d87cf20f4a6b"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L237)

<a id="read-0cb1d3e018b722"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L273)

<a id="read-5e26de65f30ee7"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L282)

<a id="read-4d505eb2dd3f3e"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L110)

<a id="read-8a55f09e6aacf3"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L128)

<a id="read-0c03acb3764678"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L147)

<a id="read-fb96ea781983f7"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L164)

<a id="read-a5269e1f6e032a"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L172)

<a id="read-260f9f7ba6c1c0"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L180)

<a id="read-8a69412f67a111"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L201)

<a id="read-7822a08e25e7d8"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L219)

<a id="read-2e7bea00ec7206"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 237 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L237)

<a id="read-5f2ee41340d257"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 273 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L273)

<a id="read-a28ce45ffef989"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{0, 0, 0}`。模板选择 `3`。 [conv3d_problems.h 第 282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_problems.h#L282)

<a id="read-dc884f908d8e3d"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L111)

<a id="read-de5c7b0d4433e1"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L112)

<a id="read-5cf04f3dc95713"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L118)

<a id="read-74ea5c474162f9"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L119)

<a id="read-93d38f6e2c26ee"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L120)

<a id="read-408efafc8e232f"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L127)

<a id="read-45134d3bfa1043"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L130)

<a id="read-1360fc9bb57354"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L131)

<a id="read-3a27f39064906a"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L137)

<a id="read-e235502c323df4"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L138)

<a id="read-dd940bc10a532e"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L139)

<a id="read-ee02ddd5cf4834"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L146)

<a id="read-4ea7e124b126c4"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L149)

<a id="read-dae9f238d7cc4b"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L150)

<a id="read-3460da7c97eb41"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。实际传入 `{1, 1, 1}`。模板选择 `3`。 [conv3d_problems.h 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L156)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
