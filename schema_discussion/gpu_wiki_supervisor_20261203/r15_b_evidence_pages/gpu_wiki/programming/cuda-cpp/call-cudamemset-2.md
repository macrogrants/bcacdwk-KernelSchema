# cudaMemset · 调用时的参数与作用域（2）

以低 8 位重复填充目标字节，按 float 等类型初始化时须复查位型。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-61e93c90a159dd"></a> `ncclChannel`：目标为 `*ucptr`，字节值为 `0`，字节数为 `ucsize`。 [nvls.cc 第 335 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/nvls.cc#L335)

<a id="args-2640e95388c71e"></a> `ncclEpGroup`：目标为 `ep_group->ht_buffers.combine_rdma_inter_node_group_flags`，字节值为 `0`，字节数为 `flags_sz`。 [nccl_ep.cc 第 749 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L749)

<a id="args-6d3bc40fd2ae6f"></a> `ncclEpGroup`：目标为 `ep_group->ht_buffers.rdma_inter_node_group_flags`，字节值为 `0`，字节数为 `flags_sz`。 [nccl_ep.cc 第 745 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L745)

<a id="args-13621db331de26"></a> `ncclEpGroup`：目标为 `ep_group->rdma_buffer`，字节值为 `0`，字节数为 `ep_group->config.rdma_buffer_size`。 [nccl_ep.cc 第 1054 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1054)

<a id="args-bec0bcd6fa3dd2"></a> `ncclNDTensor`：目标为 `nccl_barrier_var`，字节值为 `0`，字节数为 `sizeof(int)`。 [nccl_ep.cc 第 142 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L142)

<a id="args-61fa045418da05"></a> `putParams`：目标为 `ptr_.get()`，字节值为 `0`，字节数为 `sizeof(T)`。 [single_write_test.cu 第 92 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L92)

<a id="args-436fb1dc42e4e9"></a> `sharedResources`：目标为 `(char*)collNet->cudaBuff + *size/2`，字节值为 `0x66`，字节数为 `*size/2`。 [coll_net.cc 第 412 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L412)

<a id="args-b4c2e5e28a3fed"></a> `sharedResources`：目标为 `collNet->cudaBuff`，字节值为 `0x33`，字节数为 `*size/2`。 [coll_net.cc 第 411 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L411)

<a id="args-68faf83ac8a00f"></a> `sockaddr_in`：目标为 `last_posted_flags`，字节值为 `0`，字节数为 `sizeof(uint64_t)`。 [gpunetio_backend.cpp 第 239 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L239)

<a id="args-29d4492583c92d"></a> `sockaddr_in`：目标为 `last_rsvd_flags`，字节值为 `0`，字节数为 `sizeof(uint64_t)`。 [gpunetio_backend.cpp 第 226 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L226)

<a id="args-60b334f4cf51fb"></a> `sockaddr_in`：目标为 `xferReqRingGpu`，字节值为 `0`，字节数为 `sizeof(struct docaXferReqGpu) * DOCA_XFER_REQ_MAX`。 [gpunetio_backend.cpp 第 213 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L213)

<a id="args-4a78984255ec17"></a> `testHndlIterator`：目标为 `addr`，字节值为 `byte`，字节数为 `len`。 [ucx_backend_test.cpp 第 234 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_backend_test.cpp#L234)

[返回cudaMemset 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
