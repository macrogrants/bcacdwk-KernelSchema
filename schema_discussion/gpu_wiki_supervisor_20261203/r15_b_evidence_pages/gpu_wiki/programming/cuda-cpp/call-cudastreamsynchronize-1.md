# cudaStreamSynchronize · 调用时的参数与作用域（1）

主机只等待指定 stream 的此前操作完成。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e2d08e3caaad05"></a> 流为 `0`。 [tu_b.cu 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_b.cu#L34)

<a id="args-011effc48afe10"></a> 流为 `ctx.fence()`。 [1f1b.cu 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/1f1b.cu#L82)

<a id="args-ec7df0d7281b22"></a> 流为 `s`。 [ep_test.cu 第 339 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L339)

<a id="args-db9e9a437e5aba"></a> 流为 `stream`。 [gpu_timer.cpp 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/gpu_timer.cpp#L93)

<a id="args-4daf8fd42d4b2c"></a> 流为 `stream2`。 [task_fence.cu 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/freeze/task_fence.cu#L84)

<a id="args-750bb2f19b6f75"></a> 流为 `streams[i]`。 [operation_profiler.cu 第 844 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/operation_profiler.cu#L844)

<a id="args-98c23f5453dd03"></a> `CudaRAII`：流为 `cuda_raii.stream`。 [testbed_sparse_gemm_compressor.hpp 第 361 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L361)

<a id="args-eb42d860d561c2"></a> `HighThroughputBytes`：流为 `stream`。 [ep_bench.cu 第 1586 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1586)

<a id="args-a5840a1fb1d8f9"></a> `OR_op`：流为 `stream`。 [slice_custom_op.cu 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/slice_custom_op.cu#L64)

<a id="args-efe92c67241532"></a> `PairedBenchResult`：流为 `stream`。 [ep_bench.cu 第 1092 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1092)

<a id="args-4469921c132023"></a> `Result`：流为 `stream`。 [95_blackwell_gemm_green_context.cu 第 504 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L504)

<a id="args-d951f68a2eb129"></a> `Result`：流为 `stream_arr[device_idx]`。 [65_distributed_gemm.cu 第 701 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L701)

<a id="args-53f77f19b4c67c"></a> `ScaleLayout`：流为 `stream`。 [mixed_dtype_utils.hpp 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L176)

<a id="args-c5a5e1895b418d"></a> `SmVersionCacheTag`：流为 `stream`。 [util_device.cuh 第 465 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_device.cuh#L465)

<a id="args-3f9de2b33c0bb8"></a> `TestReduceIntoDeviceNoSync`：流为 `s`。 [reduce_into.cu 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/reduce_into.cu#L82)

<a id="args-8a05146bde4cc6"></a> `TestScanDeviceDevice`：流为 `s`。 [scan.cu 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scan.cu#L152)

<a id="args-47f7539f229410"></a> `TestSortByKeyDeviceDevice`：流为 `s`。 [sort_by_key.cu 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort_by_key.cu#L103)

<a id="args-6d69dce001f193"></a> `TestSortDeviceDevice`：流为 `s`。 [sort.cu 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L107)

<a id="args-b1bf4df96becdb"></a> `UpdateFusionArgs`：流为 `stream`。 [sparse_gemm_operation_3x.hpp 第 447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L447)

<a id="args-4d83900c87b96f"></a> `WRAPPED_API_NAME`：流为 `stream`。 [catch2_test_launch_helper.h 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_launch_helper.h#L116)

<a id="args-cdbfa73d6e384b"></a> `WorkspaceCache`：流为 `stream`。 [fused_sampler_temperature.cu 第 397 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L397)

<a id="args-f6cb46278897a1"></a> `_CCCL_TYPE_VISIBILITY_DEFAULT`：流为 `__stream_.get()`。 [schedule_from.cuh 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/stream/schedule_from.cuh#L126)

<a id="args-f04d90834f62cc"></a> `adapter_allocator`：流为 `stream`。 [adapters.cuh 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/adapters.cuh#L184)

<a id="args-189b65a9e47830"></a> `alternate(if _CCCL_CTK_BELOW(12, 4)) else`：流为 `stream`。 [explicit_graph_while.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/explicit_graph_while.cu#L89)

<a id="args-0701bb0db4c2fb"></a> `assign_proxy`：流为 `stream`。 [rabin-karp-second-fingerprinting.cu 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/rabin-karp-second-fingerprinting.cu#L250)

<a id="args-91341f2219c6f4"></a> `async_tester_fence`：流为 `stream`。 [helpers.h 第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L202)

<a id="args-cb435a11f77dc3"></a> `body`：流为 `s`。 [09-nbody-blocked.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/09-nbody-blocked.cu#L53)

<a id="args-e8ba500a286aec"></a> `check_valid_item_op`：流为 `s`。 [unique.cu 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique.cu#L135)

<a id="args-b6eaf9f6a22551"></a> `data_block`：流为 `stream`。 [05-stencil.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/05-stencil.cu#L43)

<a id="args-95d498c7635572"></a> `execution_policy`：流为 `stream`。 [util.h 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/util.h#L126)

<a id="args-d9e2ded95802c3"></a> `hashtable_fusion_t`：流为 `s`。 [fusion_reduction.cu 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/hashtable/fusion_reduction.cu#L57)

<a id="args-3bdc00d74c6a29"></a> `hashtable_stream_interface`：流为 `stream`。 [hashtable_linearprobing.cuh 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L99)

<a id="args-1550213efdb2c5"></a> `hybrid_ep`：流为 `stream`。 [hybrid_ep.cuh 第 4508 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4508)

<a id="args-329c0e0f371c9e"></a> `if !_CCCL_CUDA_COMPILER(CLANG)`：流为 `stream`。 [launch_smoke.cu 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L24)

<a id="args-6e434978f01d31"></a> `if HAVE_CUDA`：流为 `0`。 [nixl_worker.cpp 第 493 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nixl/nixl_worker.cpp#L493)

<a id="args-0e561e15259010"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：流为 `stream`。 [nvshmem_worker.cpp 第 196 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L196)

<a id="args-35822e0189fc82"></a> `impl`：流为 `fence()`。 [graph_ctx.cuh 第 526 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_ctx.cuh#L526)

<a id="args-fbfa407f89eee5"></a> `impl`：流为 `state.submitted_stream`。 [graph_ctx.cuh 第 325 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_ctx.cuh#L325)

<a id="args-a5e832487fb39b"></a> `impl`：流为 `stream`。 [constant_logical_data.cuh 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/constant_logical_data.cuh#L75)

<a id="args-e6c22a9db7e70d"></a> `int_convertible`：流为 `stream`。 [launch_smoke.cu 第 304 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L304)

<a id="args-43d9ef82878c69"></a> `is_equal_div_10_unique`：流为 `s`。 [unique_by_key.cu 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/unique_by_key.cu#L150)

<a id="args-2069c4baa3b783"></a> `is_even_gather_if`：流为 `s`。 [gather.cu 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/gather.cu#L195)

<a id="args-05bc7e04ff2a3b"></a> `is_even_scatter_if`：流为 `s`。 [scatter.cu 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/scatter.cu#L149)

<a id="args-4de06b9e942896"></a> `less_than_five`：流为 `s`。 [replace.cu 第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/replace.cu#L275)

<a id="args-7ef075b3e14bd7"></a> `log_pdf_builder`：流为 `stream`。 [log-cdf-from-log-pdfs.cu 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/log-cdf-from-log-pdfs.cu#L103)

<a id="args-a51598c3ac5ea9"></a> `mark_present_for_each`：流为 `s`。 [for_each.cu 第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/for_each.cu#L231)

<a id="args-3866a47feeb0a5"></a> `matrix`：流为 `ctx.fence()`。 [07-cholesky-redux.cu 第 707 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-redux.cu#L707)

<a id="args-db996e4f4df540"></a> `matrix`：流为 `stream`。 [cg_dense_2D.cu 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L38)

<a id="args-a2a20920484fa1"></a> `matrix_stream_interface`：流为 `stream`。 [custom_data_interface.cu 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/custom_data_interface.cu#L179)

<a id="args-f7020f90aec7da"></a> `ncclDevCommWindowTable`：流为 `stream`。 [dev_runtime.cc 第 224 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L224)

<a id="args-926482f07eac8e"></a> `ncclDevrRegTask`：流为 `stream`。 [dev_runtime.cc 第 1527 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L1527)

<a id="args-3de19a1e3d977c"></a> `ncclDevrWindow`：流为 `stream`。 [dev_runtime.cc 第 209 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L209)

<a id="args-e57c617f7c37fe"></a> `ncclEpGroup`：流为 `stream`。 [nccl_ep.cc 第 350 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L350)

<a id="args-24724821725ee5"></a> `ncclMemManager`：流为 `stream`。 [alloc.h 第 446 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L446)

<a id="args-c4ceb279b71b64"></a> `ncclNDTensor`：流为 `stream`。 [nccl_ep.cc 第 125 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L125)

<a id="args-f2cb68766b9ae4"></a> `ncclSegmentWindow`：流为 `stream`。 [dev_runtime.cc 第 1445 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L1445)

<a id="args-8a75574651ac9c"></a> `ncclShadowPage`：流为 `stream`。 [allocator.cc 第 315 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L315)

<a id="args-607195e4a41ec1"></a> `ncclStrongStreamCapture`：流为 `ss->liveStream`。 [strongstream.cc 第 406 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/strongstream.cc#L406)

<a id="args-bcde8b375a8d04"></a> `pack_op`：流为 `stream`。 [scan-over-unitriangular-group.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/scan-over-unitriangular-group.cu#L97)

<a id="args-8ca05bc23a04ba"></a> `payload_t`：流为 `fence()`。 [stream_ctx.cuh 第 504 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L504)

<a id="args-fb6bb9b3cd13c4"></a> `payload_t`：流为 `state.submitted_stream`。 [stream_ctx.cuh 第 463 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L463)

<a id="args-089b0ad78efcb6"></a> `payload_t`：流为 `stream`。 [stream_ctx.cuh 第 560 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/stream_ctx.cuh#L560)

<a id="args-5a35a2de540cf7"></a> `return_value`：流为 `s`。 [generate.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/generate.cu#L76)

<a id="args-456a165f90c08f"></a> `scalar`：流为 `stream`。 [cg_dense_2D.cu 第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_dense_2D.cu#L220)

<a id="args-0913be5413e07d"></a> `scalar_sum_t`：流为 `s`。 [sum_multiple_places_no_refvalue.cu 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/sum_multiple_places_no_refvalue.cu#L51)

[返回cudaStreamSynchronize 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
