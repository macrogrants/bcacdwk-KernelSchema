# cudaMemsetAsync · 调用时的参数与作用域（2）

把逐字节填充排入给定流，跨流使用时需显式依赖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ed6dcd690c415a"></a> `if DG_FP8_COMPATIBLE and DG_TENSORMAP_COMPATIBLE`：目标为 `workspace.data_ptr()`，字节值为 `0`，字节数为 `workspace.nbytes()`，流为 `c10::cuda::getCurrentCUDAStream()`。 [einsum.hpp 第 33 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/einsum.hpp#L33)

<a id="args-8ab63cba098209"></a> `ifdef ENABLE_BF16`：目标为 `reinterpret_cast<void*>(input_ptr)`，字节值为 `0x0`，字节数为 `sizeof(__nv_bfloat16) * static_cast<size_t>(num_tokens) * static_cast<size_t>(hidden_size)`，流为 `stream`。 [moe_utils_binding.cu 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/moe_utils_binding.cu#L238)

<a id="args-2aff739634a8a9"></a> `ifndef FLASHINFER_BATCH_POD_CUH_`：目标为 `sm_aware_sched`，字节值为 `0`，字节数为 `sizeof(int) * (num_sm + 2)`，流为 `stream`。 [batch_pod.cuh 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L333)

<a id="args-3118112d925ca3"></a> `matrix`：目标为 `B`，字节值为 `0`，字节数为 `m * n * sizeof(double)`，流为 `stream`。 [07-potri.cu 第 577 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/07-potri.cu#L577)

<a id="args-b4e3708a220d98"></a> `ncclDevCommWindowTable`：目标为 `&tableDev->entries[i]`，字节值为 `0`，字节数为 `sizeof(tableDev->entries[i])`，流为 `stream`。 [dev_runtime.cc 第 947 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L947)

<a id="args-bfba8e26830700"></a> `ncclEpGroup`：目标为 `completion_flags_base`，字节值为 `0`，字节数为 `2 * sizeof(uint32_t)`，流为 `stream`。 [nccl_ep.cc 第 465 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L465)

<a id="args-8e1d2ec8309dfa"></a> `ncclEpGroup`：目标为 `ep_group->ep_workspace`，字节值为 `0`，字节数为 `NUM_WORKSPACE_BYTES`，流为 `stream`。 [nccl_ep.cc 第 1033 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1033)

<a id="args-5c1c4bf3b43c2b"></a> `ncclEpGroup`：目标为 `grid_barrier_base`，字节值为 `0`，字节数为 `sizeof(uint32_t)`，流为 `stream`。 [nccl_ep.cc 第 474 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L474)

<a id="args-0b63c1e1c165d1"></a> `ncclEpHandle`：目标为 `dense_output_prob`，字节值为 `0`，字节数为 `dense_output_prob_size`，流为 `stream`。 [nccl_ep.cc 第 2383 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2383)

<a id="args-5380edd8f14429"></a> `ncclEpHandle`：目标为 `dense_prob`，字节值为 `0`，字节数为 `dense_prob_size`，流为 `stream`。 [nccl_ep.cc 第 2000 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2000)

<a id="args-4eadea769f9c5a"></a> `ncclEpHandle`：目标为 `group->ht_buffers.combine_expert_input_prob_buffer_ptrs[group->rank_in_node]`，字节值为 `0`，字节数为 `dense_prob_size`，流为 `stream`。 [nccl_ep.cc 第 2361 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2361)

<a id="args-36b717cd06413b"></a> `ncclEpHandle`：目标为 `handle->hybridep.attn_to_rdma_map`，字节值为 `0`，字节数为 `attn_to_rdma_bytes`，流为 `stream`。 [nccl_ep.cc 第 1662 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1662)

<a id="args-50b7ba7a0e401e"></a> `ncclEpHandle`：目标为 `handle->hybridep.local_expert_routing_map`，字节值为 `0`，字节数为 `local_expert_routing_bytes`，流为 `stream`。 [nccl_ep.cc 第 1666 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1666)

<a id="args-fa1ace7e0357a6"></a> `ncclEpHandle`：目标为 `handle->hybridep.num_tokens_for_experts`，字节值为 `0`，字节数为 `sizeof(*handle->hybridep.num_tokens_for_experts)`，流为 `stream`。 [nccl_ep.cc 第 1668 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1668)

<a id="args-493dc3a83e2467"></a> `ncclEpHandle`：目标为 `handle->hybridep.rdma_to_attn_map`，字节值为 `0`，字节数为 `rdma_to_attn_bytes`，流为 `stream`。 [nccl_ep.cc 第 1659 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1659)

<a id="args-765893e59f3891"></a> `ncclEpHandle`：目标为 `handle->hybridep.sparse_to_dense_map`，字节值为 `0xFF`，字节数为 `sparse_to_dense_bytes`，流为 `stream`。 [nccl_ep.cc 第 1671 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1671)

<a id="args-966389b2ae4c76"></a> `ncclEpHandle`：目标为 `local_routing_send_ptr`，字节值为 `0`，字节数为 `routing_send_bytes`，流为 `stream`。 [nccl_ep.cc 第 1656 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1656)

<a id="args-7c7525296edeea"></a> `ncclMemManager`：目标为 `(void*)dst`，字节值为 `value`，字节数为 `nelem * ncclSizeOfT<T>()`，流为 `stream`。 [alloc.h 第 504 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L504)

<a id="args-85c13b79f314ec"></a> `ncclMemManager`：目标为 `*ptr`，字节值为 `0`，字节数为 `nelem*ncclSizeOfT<T>()`，流为 `stream`。 [alloc.h 第 445 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L445)

<a id="args-dcdb6d91a9fec5"></a> `ncclSegmentWindow`：目标为 `win->userPtr`，字节值为 `0`，字节数为 `bufSizeTotal`，流为 `stream`。 [dev_runtime.cc 第 1442 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L1442)

<a id="args-ccc65c93cae063"></a> `ncclShadowPage`：目标为 `devObj`，字节值为 `0`，字节数为 `size`，流为 `stream`。 [allocator.cc 第 401 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L401)

<a id="args-38141887d0c19f"></a> `ncclShadowPage`：目标为 `page->devObjs`，字节值为 `0`，字节数为 `pageSize`，流为 `stream`。 [allocator.cc 第 387 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L387)

<a id="args-4203eca3f3f36b"></a> `scalar`：目标为 `sX.data_handle()`，字节值为 `42`，字节数为 `sX.size() * sizeof(char)`，流为 `stream`。 [stream_ctx.cuh 第 934 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L934)

[返回cudaMemsetAsync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
