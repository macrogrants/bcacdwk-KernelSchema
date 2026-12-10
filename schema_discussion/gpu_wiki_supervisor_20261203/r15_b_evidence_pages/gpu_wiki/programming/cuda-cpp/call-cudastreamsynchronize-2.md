# cudaStreamSynchronize · 调用时的参数与作用域（2）

主机只等待指定 stream 的此前操作完成。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c4c31443c7aa54"></a> `scalar_sum_t`：流为 `stream`。 [sum.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum.cu#L102)

<a id="args-8999e250ea25bd"></a> `slice_reduction_op`：流为 `s`。 [slice_reduction_ops.cuh 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice_reduction_ops.cuh#L117)

<a id="args-0cd2e2d125a95d"></a> `sockaddr_in`：流为 `0`。 [gpunetio_backend.cpp 第 327 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L327)

<a id="args-37c4e4b8e58a35"></a> `sockaddr_in`：流为 `post_stream[i]`。 [gpunetio_backend.cpp 第 368 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L368)

<a id="args-d81c1abb74a2ca"></a> `sockaddr_in`：流为 `wait_stream`。 [gpunetio_backend.cpp 第 332 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L332)

<a id="args-1ab391ab8560b9"></a> `test_callback_resource`：流为 `test_stream`。 [context_resource_test.cu 第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/context/context_resource_test.cu#L196)

<a id="args-b49891eb202b95"></a> `uncached_stream_allocator`：流为 `dstream.stream`。 [stream_ctx.cuh 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L91)

<a id="args-80505a080dbc13"></a> `vector`：流为 `stream`。 [cg_dense_2D.cu 第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L113)

<a id="args-33d6d30ada4d87"></a> `with_get_stream_method`：流为 `stream.get()`。 [catch2_test_device_transform_env.cu 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_env.cu#L122)

[返回cudaStreamSynchronize 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
