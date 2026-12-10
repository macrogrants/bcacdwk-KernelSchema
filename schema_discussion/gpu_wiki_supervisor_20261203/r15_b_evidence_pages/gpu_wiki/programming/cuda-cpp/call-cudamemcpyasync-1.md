# cudaMemcpyAsync · 调用时的参数与作用域（1）

将拷贝排入实际 stream，消费或复用前建立所需依赖；主机范围重叠另受内存类型限制。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8c532412b60d64"></a> 目标为 `&h_result`，源为 `d_result`，字节为 `sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream`。 [data_place_vmm.cu 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L128)

<a id="args-f61997a022a5b5"></a> 目标为 `&sum`，源为 `d_sum`，字节为 `sizeof(double)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream`。 [jacobi.cu 第 336 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L336)

<a id="args-2e40aeaf6e0a3b"></a> 目标为 `a_h.data()`，源为 `a.data()`，字节为 `num_items * sizeof(type)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream.get()`。 [transform.cu 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/transform.cu#L52)

<a id="args-77f714ac081062"></a> 目标为 `b_h.data()`，源为 `b.data()`，字节为 `num_items * sizeof(type)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream.get()`。 [transform.cu 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/transform.cu#L54)

<a id="args-8dd4bd928ce7f9"></a> 目标为 `batch_strides_dev`，源为 `batch_strides.get()`，字节为 `sizeof(int64_t) * b`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [cudnn_sdpa_kernel_launcher.cu 第 1089 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L1089)

<a id="args-c7f7d45b5089ca"></a> 目标为 `d_A`，源为 `A`，字节为 `sizeof(float) * N_ROWS * N_ROWS`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream1`。 [jacobi.cu 第 604 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L604)

<a id="args-723d1b16d5261c"></a> 目标为 `d_b`，源为 `b`，字节为 `sizeof(double) * N_ROWS`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream1`。 [jacobi.cu 第 605 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L605)

<a id="args-0e2a5c76de65cf"></a> 目标为 `default_scale`，源为 `&one`，字节为 `sizeof(float)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [rmsnorm_silu.cu 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rmsnorm_silu.cu#L89)

<a id="args-eb51ad444e9b0c"></a> 目标为 `host_vector.data()`，源为 `buffer.data()`，字节为 `buffer.size() * sizeof(int)`，方向为 `cudaMemcpyDefault`，stream为 `_stream.get()`。 [fill.cu 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/algorithm/fill.cu#L33)

<a id="args-7c58788d9b406e"></a> 目标为 `reg_buffer`，源为 `inp.data_ptr()`，字节为 `input_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [vllm_custom_all_reduce.cu 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/vllm_custom_all_reduce.cu#L81)

<a id="args-b6461bef20ea7b"></a> 目标为 `result_h.data()`，源为 `result.data()`，字节为 `num_items * sizeof(type)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream.get()`。 [transform.cu 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/transform.cu#L57)

<a id="args-8561c53af829fa"></a> 目标为 `sTMP.data_handle()`，源为 `sX.data_handle()`，字节为 `n * sizeof(int)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `s`。 [03-temporary-data.cu 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/03-temporary-data.cu#L52)

<a id="args-8518f0f2861d2b"></a> 目标为 `sX.data_handle()`，源为 `sY.data_handle()`，字节为 `n * sizeof(int)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `s`。 [03-temporary-data.cu 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/03-temporary-data.cu#L54)

<a id="args-7e8cdcf1e6eff1"></a> 目标为 `sY.data_handle()`，源为 `sTMP.data_handle()`，字节为 `n * sizeof(int)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `s`。 [03-temporary-data.cu 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/03-temporary-data.cu#L57)

<a id="args-b481cd517ee9f9"></a> 目标为 `tma_descriptor_start`，源为 `tma_desc_host.get()`，字节为 `sizeof(tma::cudaTmaDesc) * (5 * b)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [cudnn_sdpa_kernel_launcher.cu 第 1092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L1092)

<a id="args-8ead9a565215b2"></a> 目标为 `workspace_start`，源为 `packed_tma_desc.get()`，字节为 `sizeof(tma::cudaTmaDesc) * (4 * b)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [cudnn_sdpa_kernel_launcher.cu 第 689 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L689)

<a id="args-f8a4f1c270d7cd"></a> `BaseGrouped`：目标为 `workspace`，源为 `data`，字节为 `bytes`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [base_grouped.h 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L131)

<a id="args-a0b5dc6426afd9"></a> `DecodePlanInfo`：目标为 `int_buffer`，源为 `page_locked_int_buffer`，字节为 `num_bytes_to_copy`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [scheduler.cuh 第 489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L489)

<a id="args-64e489f9dc0220"></a> `DistributedGemmState`：目标为 `state_.memcpy_source_ptr_array[iteration]`，源为 `state_.memcpy_remote_ptr_array[iteration]`，字节为 `state_.memcpy_bytes[iteration]`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [dist_gemm_universal_wrapper.hpp 第 578 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L578)

<a id="args-8423c1e9159a81"></a> `FreqCacheEntry`：目标为 `cache.d_ptr`，源为 `h_freq_table`，字节为 `table_size * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [fused_qk_rmsnorm_rope.cuh 第 711 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_qk_rmsnorm_rope.cuh#L711)

<a id="args-82350573818b68"></a> `GridQueue`：目标为 `&fill_size`，源为 `d_counters + FILL`，字节为 `sizeof(OffsetT)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream`。 [grid_queue.cuh 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/grid/grid_queue.cuh#L147)

<a id="args-f4b96c103e5774"></a> `GridQueue`：目标为 `d_counters`，源为 `counters`，字节为 `sizeof(OffsetT) * 2`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [grid_queue.cuh 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/grid/grid_queue.cuh#L108)

<a id="args-edc14210a04317"></a> `HolisticPlanInfo`：目标为 `int_buffer`，源为 `page_locked_int_buffer`，字节为 `num_bytes_to_copy`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [scheduler.cuh 第 1357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L1357)

<a id="args-e4f3bca4dd5100"></a> `MLAPlanInfo`：目标为 `int_buffer`，源为 `page_locked_int_buffer`，字节为 `num_bytes_to_copy`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [scheduler.cuh 第 1696 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L1696)

<a id="args-51b694de24db5d"></a> `OR_op`：目标为 `sC.data_handle()`，源为 `sA.data_handle()`，字节为 `sA.extent(0) * sizeof(bool)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [slice_custom_op.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/slice_custom_op.cu#L55)

<a id="args-213fdb51e587d1"></a> `OR_op`：目标为 `sC.data_handle()`，源为 `sB.data_handle()`，字节为 `sB.extent(0) * sizeof(bool)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [slice_custom_op.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/slice_custom_op.cu#L60)

<a id="args-d26f1a00df5c65"></a> `PassConfig`：目标为 `d_keys.Alternate()`，源为 `d_keys.Current()`，字节为 `num_items * kernel_source.KeySize()`，方向为 `cudaMemcpyDefault`，stream为 `stream`。 [dispatch_radix_sort.cuh 第 1071 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L1071)

<a id="args-2352bea19b135b"></a> `PassConfig`：目标为 `d_values.Alternate()`，源为 `d_values.Current()`，字节为 `num_items * kernel_source.ValueSize()`，方向为 `cudaMemcpyDefault`，stream为 `stream`。 [dispatch_radix_sort.cuh 第 1089 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L1089)

<a id="args-2da8259806e69a"></a> `PrefillPlanInfo`：目标为 `int_buffer`，源为 `page_locked_int_buffer`，字节为 `num_bytes_to_copy`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [scheduler.cuh 第 793 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L793)

<a id="args-bf568e9a26cde1"></a> `PrefillPlanSM90Info`：目标为 `int_buffer`，源为 `page_locked_int_buffer`，字节为 `num_bytes_to_copy`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [scheduler.cuh 第 1016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L1016)

<a id="args-8813e7184838f1"></a> `Reducer`：目标为 `params.peer_comm_buffer_ptrs[params.local_rank]`，源为 `params.local_input_buffer_ptr`，字节为 `params.elts_total * sizeof(T)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [trtllm_allreduce.cuh 第 1534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1534)

<a id="args-ffae8a61a86bea"></a> `TripleChevronFactory`：目标为 `dst`，源为 `src`，字节为 `num_bytes`，方向为 `kind`，stream为 `stream`。 [cuda_runtime.cuh 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/launcher/cuda_runtime.cuh#L84)

<a id="args-f27f0c0aafced2"></a> `UpdateFusionArgs`：目标为 `device_a_compressed_ptr`，源为 `device_a_compressed_ptr_iter1`，字节为 `tensor_ac_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [sparse_gemm_operation_3x.hpp 第 443 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L443)

<a id="args-dc65713a0f2e04"></a> `UpdateFusionArgs`：目标为 `device_a_raw_ptr`，源为 `host_a_raw_ptr`，字节为 `tensor_a_size`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [sparse_gemm_operation_3x.hpp 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L397)

<a id="args-a19d801ec8ebd5"></a> `UpdateFusionArgs`：目标为 `device_e_ptr`，源为 `device_e_ptr_iter1`，字节为 `tensor_e_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [sparse_gemm_operation_3x.hpp 第 444 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L444)

<a id="args-3d536349c50551"></a> `UpdateFusionArgs`：目标为 `host_a_raw_ptr`，源为 `device_a_raw_ptr`，字节为 `tensor_a_size`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream`。 [sparse_gemm_operation_3x.hpp 第 395 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L395)

<a id="args-ca6ee849e01825"></a> `ctxType`：目标为 `devptr`，源为 `arr`，字节为 `sizeof(T) * size`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [memoryUtils.cu 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L146)

<a id="args-b52fc7fb278b37"></a> `ctxType`：目标为 `dst`，源为 `src`，字节为 `count`，方向为 `kind`，stream为 `stream`。 [memoryUtils.cu 第 75 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L75)

<a id="args-1ffa6ccd803f90"></a> `ctxType`：目标为 `tgt`，源为 `src`，字节为 `sizeof(T) * size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [memoryUtils.cu 第 199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L199)

<a id="args-a3bc685ca83f69"></a> `execution_policy`：目标为 `dst`，源为 `src`，字节为 `sizeof(Type) * count`，方向为 `cudaMemcpyDefault`，stream为 `stream`。 [util.h 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/util.h#L125)

<a id="args-3a578086643421"></a> `execution_policy`：目标为 `dst`，源为 `src`，字节为 `sizeof(Type) * count`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [util.h 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/util.h#L157)

<a id="args-d02ac90e4a5827"></a> `hashtable_stream_interface`：目标为 `(void*) dst`，源为 `(void*) src`，字节为 `sz`，方向为 `kind`，stream为 `s`。 [hashtable_linearprobing.cuh 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L80)

<a id="args-3ea0ee40b21cb1"></a> `if defined(TLLM_HAS_ASAN)`：目标为 `dst`，源为 `src`，字节为 `count`，方向为 `kind`，stream为 `stream`。 [memoryUtils.cu 第 56 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L56)

<a id="args-2af03c6668f814"></a> `matrix_stream_interface`：目标为 `(void*) dst_instance.base`，源为 `(void*) src_instance.base`，字节为 `sz`，方向为 `kind`，stream为 `stream`。 [custom_data_interface.cu 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/custom_data_interface.cu#L156)

<a id="args-8f3cb3b50f213b"></a> `ncclCeBatchOpsParams`：目标为 `(void*)params->dsts[i]`，源为 `(void*)params->srcs[i]`，字节为 `params->sizes[i]`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [ce_coll.cc 第 366 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ce_coll.cc#L366)

<a id="args-0fab279a217d17"></a> `ncclCeInitTask`：目标为 `mcDstPtr`，源为 `comm->ceColl.ceSeqNumDev+capturing`，字节为 `sizeof(uint32_t)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [ce_coll.cc 第 150 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ce_coll.cc#L150)

<a id="args-5ad686a06687fd"></a> `ncclCeInitTask`：目标为 `peerDstPtr`，源为 `comm->ceColl.ceSeqNumDev+capturing`，字节为 `sizeof(uint32_t)`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [ce_coll.cc 第 197 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ce_coll.cc#L197)

<a id="args-8270667989f449"></a> `ncclChannelPeer`：目标为 `&comm->channels[c].devPeersHostPtr[nvlsPeer]->recv[0]`，源为 `&peer->recv[0].conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`，stream为 `hostStream`。 [nvls.cc 第 421 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/nvls.cc#L421)

<a id="args-9f05925847393c"></a> `ncclChannelPeer`：目标为 `&comm->channels[c].devPeersHostPtr[nvlsPeer]->recv[1]`，源为 `&peer->recv[1].conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`，stream为 `hostStream`。 [nvls.cc 第 423 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/nvls.cc#L423)

<a id="args-c407937736b849"></a> `ncclChannelPeer`：目标为 `&comm->channels[c].devPeersHostPtr[nvlsPeer]->send[0]`，源为 `&peer->send[0].conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`，stream为 `hostStream`。 [nvls.cc 第 420 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/nvls.cc#L420)

<a id="args-7f24741994ef3f"></a> `ncclChannelPeer`：目标为 `&comm->channels[c].devPeersHostPtr[nvlsPeer]->send[1]`，源为 `&peer->send[1].conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`，stream为 `hostStream`。 [nvls.cc 第 422 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/nvls.cc#L422)

<a id="args-d7710d260e1bd3"></a> `ncclConnector`：目标为 `&comm->channels[c].devPeersHostPtr[recvPeer]->recv[connIndex]`，源为 `&conn->conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`，stream为 `hostStream`。 [transport.cc 第 237 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport.cc#L237)

<a id="args-0a6a2f890bd74a"></a> `ncclConnector`：目标为 `&comm->channels[c].devPeersHostPtr[sendPeer]->send[connIndex]`，源为 `&conn->conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`，stream为 `hostStream`。 [transport.cc 第 218 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport.cc#L218)

<a id="args-ea3ecd17d5bac0"></a> `ncclDevCommWindowTable`：目标为 `&tableDev->entries[i]`，源为 `&tableHost->entries[i]`，字节为 `sizeof(tableHost->entries[i])`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [dev_runtime.cc 第 904 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L904)

<a id="args-663a6a11315237"></a> `ncclDevCommWindowTable`：目标为 `&tableDev->next`，源为 `&tableHost->next`，字节为 `sizeof(tableHost->next)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [dev_runtime.cc 第 909 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L909)

<a id="args-11c277957c3e5c"></a> `ncclEpHandle`：目标为 `group->ht_buffers.expert_input_token`，源为 `x->data`，字节为 `token_copy_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [nccl_ep.cc 第 2347 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2347)

<a id="args-c8b06e7918e3ac"></a> `ncclEpHandle`：目标为 `handle->hybridep.num_tokens_for_experts_host`，源为 `handle->hybridep.num_tokens_for_experts`，字节为 `sizeof(*handle->hybridep.num_tokens_for_experts_host)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream`。 [nccl_ep.cc 第 1743 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1743)

<a id="args-a2926dd673f9dc"></a> `ncclEpHandle`：目标为 `handle->hybridep.scaling_factor_staging_buffer`，源为 `scales->data`，字节为 `scales_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [nccl_ep.cc 第 1945 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1945)

<a id="args-85de8fb37d147d"></a> `ncclEpHandle`：目标为 `handle->hybridep.token_staging_buffer`，源为 `x->data`，字节为 `token_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [nccl_ep.cc 第 1934 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1934)

<a id="args-236c7bafbcc9ed"></a> `ncclEpHandle`：目标为 `recv_expert_counter->data`，源为 `per_expert_counts_device`，字节为 `static_cast<size_t>(experts_per_rank) * sizeof(int32_t)`，方向为 `cudaMemcpyDeviceToHost`，stream为 `stream`。 [nccl_ep.cc 第 1734 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1734)

<a id="args-b5d633ca8bd8b8"></a> `ncclEpHandle`：目标为 `recv_scales->data`，源为 `group->ht_buffers.dispatch_expert_output_scaling_factor_buffer_ptrs[group->rank_in_node]`，字节为 `copy_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [nccl_ep.cc 第 2135 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2135)

<a id="args-661ca75e76927d"></a> `ncclEpHandle`：目标为 `recv_x->data`，源为 `group->ht_buffers.dispatch_expert_output_token_buffer_ptrs[group->rank_in_node]`，字节为 `copy_size`，方向为 `cudaMemcpyDeviceToDevice`，stream为 `stream`。 [nccl_ep.cc 第 2090 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2090)

<a id="args-0802a80bc8b435"></a> `ncclMemManager`：目标为 `dst`，源为 `src`，字节为 `nelem*ncclSizeOfT<T>()`，方向为 `cudaMemcpyDefault`，stream为 `stream`。 [alloc.h 第 517 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L517)

<a id="args-0ba34e2d95d54a"></a> `ncclSegmentWindow`：目标为 `segmentWindowsDev`，源为 `segmentWindowsHost`，字节为 `sizeof(struct ncclSegmentWindow) * mem->numGinSegments`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [dev_runtime.cc 第 830 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L830)

<a id="args-e16829735bd7f5"></a> `ncclSegmentWindow`：目标为 `win->vidmem`，源为 `winHost`，字节为 `sizeof(struct ncclWindow_vidmem)`，方向为 `cudaMemcpyHostToDevice`，stream为 `stream`。 [dev_runtime.cc 第 1406 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L1406)

[返回cudaMemcpyAsync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
