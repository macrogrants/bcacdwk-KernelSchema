# cudaMemset · 调用时的参数与作用域（1）

以低 8 位重复填充目标字节，按 float 等类型初始化时须复查位型。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-bb9d11baf6c75b"></a> 目标为 `(void *)data_address`，字节值为 `0`，字节数为 `aligned_size`。 [nixl_gpunetio_stream_test.cu 第 265 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L265)

<a id="args-49989b3bc60b00"></a> 目标为 `(void *)data_address`，字节值为 `INITIATOR_VALUE`，字节数为 `TRANSFER_NUM_BUFFER * SIZE`。 [nixl_gpunetio_stream_test.cu 第 530 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L530)

<a id="args-ae0f08b9080eac"></a> 目标为 `(void *)data_address`，字节值为 `INITIATOR_VALUE + 1`，字节数为 `TRANSFER_NUM_BUFFER * SIZE`。 [nixl_gpunetio_stream_test.cu 第 545 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L545)

<a id="args-53123e736e8667"></a> 目标为 `*end_time_ptr`，字节值为 `0`，字节数为 `sizeof(unsigned long long)`。 [utils.cu 第 28 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L28)

<a id="args-2d0b4d97f4600d"></a> 目标为 `*matrix`，字节值为 `0`，字节数为 `sizeof_matrix`。 [basic_gemm.cu 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L208)

<a id="args-5fc2ff66a160a7"></a> 目标为 `*start_time_ptr`，字节值为 `0`，字节数为 `sizeof(unsigned long long)`。 [utils.cu 第 27 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L27)

<a id="args-06c511be64ab14"></a> 目标为 `d_out`，字节值为 `0`，字节数为 `sizeof(int)`。 [tu_b.cu 第 7 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_b.cu#L7)

<a id="args-4544ae69c95e35"></a> 目标为 `d_out`，字节值为 `0`，字节数为 `sizeof(size_t)`。 [tu_a.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_a.cu#L71)

<a id="args-95475d93fcc864"></a> 目标为 `d_recvbuff`，字节值为 `0`，字节数为 `size_bytes`。 [main.cu 第 219 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/02_alltoall_gin/main.cu#L219)

<a id="args-a49d7a54311d1a"></a> 目标为 `gpu_buffer`，字节值为 `0`，字节数为 `size`。 [nixl_gds_test.cpp 第 154 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/cuda_gds/nixl_gds_test.cpp#L154)

<a id="args-9bdcd6745a58f1"></a> 目标为 `inptr`，字节值为 `1`，字节数为 `1024`。 [atomic.uninitialized.pass.cpp 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.uninitialized.pass.cpp#L106)

<a id="args-ec355541683acf"></a> 目标为 `last_ht_barrier_counter`，字节值为 `0`，字节数为 `sizeof(uint64_t)`。 [nixl_ep.cpp 第 187 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L187)

<a id="args-e35fdca76963c3"></a> 目标为 `local_ht_barrier_counter`，字节值为 `0`，字节数为 `sizeof(uint64_t)`。 [nixl_ep.cpp 第 185 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L185)

<a id="args-bee73e7b1d471d"></a> 目标为 `mask_buffer_ptr`，字节值为 `0xff`，字节数为 `num_mask_buffer_bytes`。 [nixl_ep.cpp 第 172 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L172)

<a id="args-ee9959200cbdd7"></a> 目标为 `mask_buffer_ptr + rank`，字节值为 `0`，字节数为 `sizeof(int)`。 [nixl_ep.cpp 第 173 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L173)

<a id="args-8af3e950562e02"></a> 目标为 `maybe_lse.value().data_ptr()`，字节值为 `0`，字节数为 `sizeof(float) * batch_size * q_seqlen * num_heads * 2`。 [trtllm_fmha_v2_binding.cu 第 368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fmha_v2_binding.cu#L368)

<a id="args-90cee548380881"></a> 目标为 `raw_ptr`，字节值为 `0`，字节数为 `N * sizeof(int)`。 [unwrap_pointer.cu 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/unwrap_pointer.cu#L19)

<a id="args-db1e95ef5e191d"></a> 目标为 `rdma_buffer_ptr`，字节值为 `0`，字节数为 `num_rdma_bytes`。 [nixl_ep.cpp 第 166 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L166)

<a id="args-c22683917796fb"></a> 目标为 `result.get()`，字节值为 `0`，字节数为 `result.size() * sizeof(double)`。 [reference_abs_error.hpp 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L96)

<a id="args-e4a679723b7e80"></a> 目标为 `rmaProxyCtx->flushBufDev`，字节值为 `0`，字节数为 `flushBufSize`。 [rma_proxy.cc 第 187 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy.cc#L187)

<a id="args-8abddd6b2ea014"></a> 目标为 `rmaProxyCtx->signalsDev`，字节值为 `0`，字节数为 `signalsBufSize`。 [rma_proxy.cc 第 119 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy.cc#L119)

<a id="args-5e0376bdc0dbf0"></a> 目标为 `sendbuff[i]`，字节值为 `0`，字节数为 `size * sizeof(float)`。 [main.cc 第 114 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/main.cc#L114)

<a id="args-3de839ba6b3d0e"></a> 目标为 `sync_buffer_ptr`，字节值为 `0`，字节数为 `num_sync_buffer_bytes`。 [nixl_ep.cpp 第 180 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L180)

<a id="args-83b12b8beb6eb1"></a> 目标为 `sync_buffer_ptr + remote_rank`，字节值为 `0`，字节数为 `sizeof(int)`。 [nixl_ep.cpp 第 470 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L470)

<a id="args-71dc2a1e69df06"></a> 目标为 `sync_count_ptr`，字节值为 `0`，字节数为 `num_sync_buffer_bytes`。 [nixl_ep.cpp 第 181 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L181)

<a id="args-6448f5a9be51e8"></a> 目标为 `sync_count_ptr + remote_rank`，字节值为 `0`，字节数为 `sizeof(int)`。 [nixl_ep.cpp 第 469 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L469)

<a id="args-6b1c8bcacfaa89"></a> 目标为 `workspace_`，字节值为 `0`，字节数为 `workspace_size_`。 [handle.cu 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/handle.cu#L190)

<a id="args-a0c9edb55d4e33"></a> `BenchmarkTensors`：目标为 `eo_data`，字节值为 `0`，字节数为 `num_recv_tokens * hidden * 2`。 [ep_bench.cu 第 328 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L328)

<a id="args-abdb92011af188"></a> `BenchmarkTensors`：目标为 `input0_data`，字节值为 `0`，字节数为 `num_tokens * hidden * 2`。 [ep_bench.cu 第 279 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L279)

<a id="args-e89f9574e167d4"></a> `BwdRunner`：目标为 `block_dK.get()`，字节值为 `0`，字节数为 `block_dK.size() * sizeof(Element)`。 [88_hopper_fmha.cu 第 782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L782)

<a id="args-20147005d87356"></a> `BwdRunner`：目标为 `block_dQ.get()`，字节值为 `0`，字节数为 `block_dQ.size() * sizeof(Element)`。 [88_hopper_fmha.cu 第 781 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L781)

<a id="args-1b969a7387ae0e"></a> `BwdRunner`：目标为 `block_dV.get()`，字节值为 `0`，字节数为 `block_dV.size() * sizeof(Element)`。 [88_hopper_fmha.cu 第 783 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L783)

<a id="args-982d0157bb5df6"></a> `CUtensorMap_st`：目标为 `buf`，字节值为 `0`，字节数为 `synclog_cap * sizeof(uint32_t)`。 [nvrtc_cutlass.cuh 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L430)

<a id="args-dde65a22ae09b2"></a> `ClusterShape`：目标为 `(void*)visit_counters.get()`，字节值为 `0`，字节数为 `sizeof(int) * total_counters`。 [sm90_gemm_stream_k_scheduler.cu 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L142)

<a id="args-8fce8f53fef77e"></a> `DeviceAllocation`：目标为 `result.get()`，字节值为 `0`，字节数为 `result.size() * sizeof(double)`。 [reference_abs_error.hpp 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L153)

<a id="args-be5c804dc69039"></a> `ProblemVisitorRunner`：目标为 `visited_problems.get()`，字节值为 `-1`，字节数为 `sizeof(int32_t) * total_visits`。 [testbed_grouped_scheduler.h 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L224)

<a id="args-be12f0c3672f4a"></a> `ProblemVisitorRunner`：目标为 `visited_tiles.get()`，字节值为 `-1`，字节数为 `sizeof(int32_t) * total_visits`。 [testbed_grouped_scheduler.h 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L229)

<a id="args-c76f44d5ef0214"></a> `SingleWriteTest`：目标为 `*end_time_ptr`，字节值为 `0`，字节数为 `sizeof(unsigned long long)`。 [single_write_test.cu 第 324 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L324)

<a id="args-94037de6a8eaa8"></a> `SingleWriteTest`：目标为 `*start_time_ptr`，字节值为 `0`，字节数为 `sizeof(unsigned long long)`。 [single_write_test.cu 第 323 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L323)

<a id="args-c76f0e581fb6d7"></a> `SingleWriteTest, SingleWorkerPut`：目标为 `src_data`，字节值为 `0`，字节数为 `size`。 [single_write_test.cu 第 384 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L384)

<a id="args-a1a11f7bba0c7f"></a> `SingleWriteTest, SingleWorkerPutGap`：目标为 `src_data`，字节值为 `0`，字节数为 `size`。 [single_write_test.cu 第 511 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L511)

<a id="args-75ac05d0d115f4"></a> `__align__`：目标为 `d_c`，字节值为 `0`，字节数为 `(size_t)N * sizeof(float)`。 [notes-v2.cu 第 2876 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2876)

<a id="args-37063556fefe52"></a> `__align__`：目标为 `d_c`，字节值为 `0`，字节数为 `size_c`。 [notes-v2.cu 第 3424 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3424)

<a id="args-0a2b20a3d40751"></a> `__align__`：目标为 `d_hist`，字节值为 `0`，字节数为 `BINS * sizeof(int)`。 [notes-v2.cu 第 2906 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2906)

<a id="args-33377a9a368085"></a> `__align__`：目标为 `d_y`，字节值为 `0`，字节数为 `M * sizeof(float)`。 [notes-v2.cu 第 3311 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3311)

<a id="args-b55429f71483a3"></a> `__align__`：目标为 `d_y`，字节值为 `0`，字节数为 `sizeof(float)`。 [notes-v2.cu 第 2728 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2728)

<a id="args-cccdd45bbc0d25"></a> `calculate_problem_sizes`：目标为 `device_buffer`，字节值为 `0`，字节数为 `sizeof(T) * problem_size`。 [host_device_comparison.h 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/host_device_comparison.h#L98)

<a id="args-64aa1b1e2f7d5b"></a> `ctxType`：目标为 `static_cast<void*>(ptr)`，字节值为 `0`，字节数为 `sizeof(T) * size`。 [memoryUtils.cu 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L104)

<a id="args-86d223b940c1c4"></a> `doca_gpu_dev_verbs_qp`：目标为 `qp_gverbs->qp_cpu->cq_sq.cqe_daddr`，字节值为 `0xff`，字节数为 `qp_gverbs->qp_cpu->cq_sq.cqe_num * qp_gverbs->qp_cpu->cq_sq.cqe_size`。 [doca_gpunetio.cpp 第 1211 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L1211)

<a id="args-14e4c71dd7d8a6"></a> `doca_gpu_dev_verbs_qp`：目标为 `qp_gverbs->qp_cpu->sq_dbrec`，字节值为 `0`，字节数为 `sizeof(uint32_t)`。 [doca_gpunetio.cpp 第 1201 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L1201)

<a id="args-605abff981fc76"></a> `doca_gpu_dev_verbs_qp`：目标为 `qp_gverbs->qp_cpu->sq_wqe_daddr`，字节值为 `0`，字节数为 `qp_gverbs->qp_cpu->sq_wqe_num * sizeof(struct doca_gpu_dev_verbs_wqe)`。 [doca_gpunetio.cpp 第 1221 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L1221)

<a id="args-ecd4ae46b51aa0"></a> `ginProxyCtx`：目标为 `proxyCtx->signalsDev`，字节值为 `0`，字节数为 `signalsBufSize`。 [gin_host_proxy.cc 第 481 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host_proxy.cc#L481)

<a id="args-bd5780e308b641"></a> `ibv_mr`：目标为 `this->gpu_ptr`，字节值为 `0`，字节数为 `num_elements * sizeof(T)`。 [gin_host_gdaki.cc 第 237 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/gin_host_gdaki.cc#L237)

<a id="args-24ba10758560bb"></a> `if HAVE_CUDA`：目标为 `addr`，字节值为 `memset_value`，字节数为 `buffer_size`。 [nixl_worker.cpp 第 424 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nixl/nixl_worker.cpp#L424)

<a id="args-1acbafeb2a71aa"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：目标为 `addr`，字节值为 `XFERBENCH_INITIATOR_BUFFER_ELEMENT`，字节数为 `buffer_size`。 [nvshmem_worker.cpp 第 63 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L63)

<a id="args-ae3991eee4110d"></a> `if HAVE_NVSHMEM && HAVE_CUDA`：目标为 `addr`，字节值为 `XFERBENCH_TARGET_BUFFER_ELEMENT`，字节数为 `buffer_size`。 [nvshmem_worker.cpp 第 65 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nvshmem/nvshmem_worker.cpp#L65)

<a id="args-bccb220f08753f"></a> `if defined(CUTLASS_ENABLE_SYNCLOG) & if defined(__NVCC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))`：目标为 `buf`，字节值为 `0`，字节数为 `synclog_cap * sizeof(uint32_t)`。 [synclog.hpp 第 308 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L308)

<a id="args-0ebf84e158d898"></a> `ifdef HAVE_CUDA`：目标为 `gpu_buffer`，字节值为 `0`，字节数为 `size`。 [nixl_object_test.cpp 第 210 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/object/nixl_object_test.cpp#L210)

<a id="args-4620a51f4f253a"></a> `ifdef USE_VRAM`：目标为 `buffer[0]`，字节值为 `0xbb`，字节数为 `buf_size`。 [ucx_worker_test.cpp 第 162 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L162)

<a id="args-9e1c9dd1f2fc90"></a> `ifdef USE_VRAM`：目标为 `buffer[0]`，字节值为 `0xda`，字节数为 `buf_size`。 [ucx_worker_test.cpp 第 129 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L129)

<a id="args-455b50132f2b69"></a> `ifdef USE_VRAM`：目标为 `buffer[1]`，字节值为 `0xbb`，字节数为 `buf_size`。 [ucx_worker_test.cpp 第 128 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L128)

<a id="args-1e873fb41dc78f"></a> `ifdef USE_VRAM`：目标为 `buffer[1]`，字节值为 `0xbb`，字节数为 `buf_size / 3`。 [ucx_worker_test.cpp 第 163 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L163)

<a id="args-62afb10f7ce4bc"></a> `ifdef USE_VRAM`：目标为 `buffer[1] + buf_size / 3`，字节值为 `0xda`，字节数为 `buf_size - buf_size / 3`。 [ucx_worker_test.cpp 第 164 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L164)

<a id="args-3d02c9f3303a12"></a> `ifndef FLASHINFER_POD_CUH_`：目标为 `tbAssign`，字节值为 `0`，字节数为 `sizeof(int) * (num_sm + 2)`。 [pod.cuh 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L415)

<a id="args-de2031ac14266c"></a> `ifndef NIXL_TEST_GTEST_PLUGINS_MEMORY_HANDLER_H & ifdef HAVE_CUDA`：目标为 `buf_`，字节值为 `0x00`，字节数为 `len_`。 [memory_handler.h 第 225 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/memory_handler.h#L225)

[返回cudaMemset 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
