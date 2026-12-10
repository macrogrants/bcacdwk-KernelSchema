# cudaMemcpy · 调用时的参数与作用域（2）

API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5050ffc074d473"></a> 目标为 `recv_topk_weights_host`，源为 `output1_data`，字节为 `num_recv_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 540 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L540)

<a id="args-6399f044343caf"></a> 目标为 `result_C.data()`，源为 `C`，字节为 `count_C * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [batched_gemm.cu 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L415)

<a id="args-8b8ac53fc47166"></a> 目标为 `result_host`，源为 `result.get()`，字节为 `result.size() * sizeof(double)`，方向为 `cudaMemcpyDefault`。 [reference_abs_error.hpp 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/reference/reference_abs_error.hpp#L119)

<a id="args-4227ec30209fe0"></a> 目标为 `second_combine_output`，源为 `cached_comb_out_data`，字节为 `num_tokens * hidden * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 833 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L833)

<a id="args-bd494d75bfd3d3"></a> 目标为 `second_combine_topk_weights`，源为 `cached_comb_tw_data`，字节为 `num_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 838 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L838)

<a id="args-247a66b629c94c"></a> 目标为 `second_dispatch_output0`，源为 `cached_out0_data`，字节为 `num_recv_tokens * hidden * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 827 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L827)

<a id="args-61fb6481841389"></a> 目标为 `sendbuff[i]`，源为 `&rank_value`，字节为 `sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [main.cc 第 116 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/main.cc#L116)

<a id="args-81580f6cc17ce0"></a> 目标为 `static_cast<uint8_t*>(expert_outputs_data) + offset_bytes`，源为 `expert_outputs_host`，字节为 `config.max_tokens_per_rank * hidden * 2`，方向为 `cudaMemcpyHostToDevice`。 [ep_test.cu 第 635 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L635)

<a id="args-65997a2a760bf5"></a> 目标为 `tma_map_d`，源为 `&tma_map_host`，字节为 `sizeof(CUtensorMap)`，方向为 `cudaMemcpyHostToDevice`。 [hgemm_wgmma_fp16acc_stages_tn.cu 第 119 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L119)

<a id="args-c100ffbf085ace"></a> 目标为 `topk_idx_data`，源为 `topk_idx_host`，字节为 `num_tokens * top_k * sizeof(int64_t)`，方向为 `cudaMemcpyHostToDevice`。 [ep_test.cu 第 322 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L322)

<a id="args-c49ffd7d8c5a3f"></a> 目标为 `topk_weights_data`，源为 `topk_weights_host`，字节为 `num_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [ep_test.cu 第 414 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L414)

<a id="args-c44ca9042f6ad6"></a> 目标为 `x_device`，源为 `x_host`，字节为 `N * sizeof(half)`，方向为 `cudaMemcpyHostToDevice`。 [relu.cu 第 128 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L128)

<a id="args-9f5e816fa22c1e"></a> 目标为 `y_host`，源为 `y_device`，字节为 `N * sizeof(half)`，方向为 `cudaMemcpyDeviceToHost`。 [relu.cu 第 161 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L161)

<a id="args-219a11a8308530"></a> `BaseGrouped`：目标为 `workspace`，源为 `data`，字节为 `bytes`，方向为 `cudaMemcpyHostToDevice`。 [base_grouped.h 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L131)

<a id="args-f30f95b982e095"></a> `BenchmarkTensors`：目标为 `dtw_data`，源为 `topk_weights_host`，字节为 `num_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [ep_bench.cu 第 293 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L293)

<a id="args-bbe0dd5d9c4a93"></a> `BenchmarkTensors`：目标为 `input0_data`，源为 `token_data_host`，字节为 `token_size * sizeof(uint16_t)`，方向为 `cudaMemcpyHostToDevice`。 [ep_bench.cu 第 476 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L476)

<a id="args-0e30d8d3298d18"></a> `BenchmarkTensors`：目标为 `tw_data`，源为 `topk_weights_host`，字节为 `num_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [ep_bench.cu 第 501 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L501)

<a id="args-46c1a301f9c84d"></a> `BlockPrefixCallbackMaxOp`：目标为 `d_data`，源为 `h_data`，字节为 `128 * sizeof(int)`，方向为 `cudaMemcpyHostToDevice`。 [example_block_scan.cu 第 863 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L863)

<a id="args-ffc5b25c9904f6"></a> `BlockPrefixCallbackMaxOp`：目标为 `d_data`，源为 `h_data`，字节为 `num_items * sizeof(int)`，方向为 `cudaMemcpyHostToDevice`。 [example_block_scan.cu 第 832 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L832)

<a id="args-0e2af9b476dff5"></a> `BlockPrefixCallbackMaxOp`：目标为 `h_data`，源为 `d_data`，字节为 `128 * sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [example_block_scan.cu 第 865 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L865)

<a id="args-4e9aa4dfd3d386"></a> `BlockPrefixCallbackMaxOp`：目标为 `h_data`，源为 `d_data`，字节为 `num_items * sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [example_block_scan.cu 第 834 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L834)

<a id="args-f662ce93952fba"></a> `CustomAllreduce`：目标为 `d_data`，源为 `&data`，字节为 `sizeof(RankData)`，方向为 `cudaMemcpyHostToDevice`。 [vllm_custom_all_reduce.cuh 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L397)

<a id="args-321c6a4bb4d452"></a> `CustomAllreduce`：目标为 `d_rank_data_base_`，源为 `rank_data.data()`，字节为 `sizeof(RankData) * num_buffers`，方向为 `cudaMemcpyHostToDevice`。 [vllm_custom_all_reduce.cuh 第 426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L426)

<a id="args-128ea2b14b15f6"></a> `DeviceAllocation`：目标为 `ptr_`，源为 `ptr`，字节为 `sz * sizeof(T)`，方向为 `cudaMemcpyDefault`。 [reference_abs_error.hpp 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L81)

<a id="args-a06194839df605"></a> `DeviceAllocation`：目标为 `result_host`，源为 `result.get()`，字节为 `result.size() * sizeof(double)`，方向为 `cudaMemcpyDefault`。 [reference_abs_error.hpp 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L176)

<a id="args-f1b77e2d25de39"></a> `GreaterThan`：目标为 `d_in`，源为 `h_in`，字节为 `sizeof(int) * num_items`，方向为 `cudaMemcpyHostToDevice`。 [example_device_select_if.cu 第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_select_if.cu#L177)

<a id="args-aebe4217924aff"></a> `GroupedGemmOperation3xBase`：目标为 `this->strideA_device.data()`，源为 `strideA_host.data()`，字节为 `sizeof(typename Operator::GemmKernel::InternalStrideA) * num_groups`，方向为 `cudaMemcpyHostToDevice`。 [grouped_gemm_operation_3x.hpp 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L129)

<a id="args-57434e83a9fa0e"></a> `GroupedGemmOperation3xBase`：目标为 `this->strideB_device.data()`，源为 `strideB_host.data()`，字节为 `sizeof(typename Operator::GemmKernel::InternalStrideB) * num_groups`，方向为 `cudaMemcpyHostToDevice`。 [grouped_gemm_operation_3x.hpp 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L134)

<a id="args-ef7870bb0eda57"></a> `GroupedGemmOperation3xBase`：目标为 `this->strideC_device.data()`，源为 `strideC_host.data()`，字节为 `sizeof(typename Operator::GemmKernel::InternalStrideC) * num_groups`，方向为 `cudaMemcpyHostToDevice`。 [grouped_gemm_operation_3x.hpp 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L139)

<a id="args-7156ff780687bd"></a> `GroupedGemmOperation3xBase`：目标为 `this->strideD_device.data()`，源为 `strideD_host.data()`，字节为 `sizeof(typename Operator::GemmKernel::InternalStrideD) * num_groups`，方向为 `cudaMemcpyHostToDevice`。 [grouped_gemm_operation_3x.hpp 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L144)

<a id="args-9129ae14ba3091"></a> `HighThroughputBytes`：目标为 `eo_data`，源为 `output0_data`，字节为 `data_size`，方向为 `cudaMemcpyDeviceToDevice`。 [ep_bench.cu 第 2212 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L2212)

<a id="args-144d29bb29b861"></a> `HighThroughputBytes`：目标为 `topk_idx_data`，源为 `topk_idx_host`，字节为 `num_tokens * top_k * sizeof(int64_t)`，方向为 `cudaMemcpyHostToDevice`。 [ep_bench.cu 第 1948 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1948)

<a id="args-93858542a01dd9"></a> `ModOp`：目标为 `h_decoded_out`，源为 `d_decoded_out`，字节为 `(*h_num_decoded_total) * sizeof(*h_decoded_out)`，方向为 `cudaMemcpyDeviceToHost`。 [catch2_test_block_run_length_decode.cu 第 392 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L392)

<a id="args-a126e886c5f9be"></a> `ModOp`：目标为 `h_num_decoded_total`，源为 `&d_decoded_offsets[num_blocks]`，字节为 `sizeof(*h_num_decoded_total)`，方向为 `cudaMemcpyDeviceToHost`。 [catch2_test_block_run_length_decode.cu 第 373 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L373)

<a id="args-8cd706f7781775"></a> `ModOp`：目标为 `h_relative_offsets`，源为 `d_relative_offsets`，字节为 `(*h_num_decoded_total) * sizeof(*h_relative_offsets)`，方向为 `cudaMemcpyDeviceToHost`。 [catch2_test_block_run_length_decode.cu 第 397 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L397)

<a id="args-493fbf311fdb24"></a> `Options`：目标为 `A_fp8_host.data()`，源为 `A`，字节为 `sizeof(ElementA) * A_fp8_host.size()`，方向为 `cudaMemcpyDeviceToHost`。 [ada_fp8_blockwise.cu 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L170)

<a id="args-02d3888c162b2e"></a> `Options`：目标为 `B_fp8_host.data()`，源为 `B`，字节为 `sizeof(ElementB) * B_fp8_host.size()`，方向为 `cudaMemcpyDeviceToHost`。 [ada_fp8_blockwise.cu 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L175)

<a id="args-3c870cbad206b7"></a> `Options`：目标为 `C_bf16_host.data()`，源为 `C`，字节为 `sizeof(ElementOutput) * C_bf16_host.size()`，方向为 `cudaMemcpyDeviceToHost`。 [ada_fp8_blockwise.cu 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L180)

<a id="args-f5d4264595b87e"></a> `Options`：目标为 `D_bf16_host.data()`，源为 `D`，字节为 `sizeof(ElementOutput) * D_bf16_host.size()`，方向为 `cudaMemcpyDeviceToHost`。 [ada_fp8_blockwise.cu 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L185)

<a id="args-f1488de2713a94"></a> `Options`：目标为 `ScaleA.data()`，源为 `scale_A`，字节为 `sizeof(ElementScale) * ScaleA.size()`，方向为 `cudaMemcpyDeviceToHost`。 [ada_fp8_blockwise.cu 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L190)

<a id="args-55a4d0b43d255c"></a> `Options`：目标为 `ScaleB.data()`，源为 `scale_B`，字节为 `sizeof(ElementScale) * ScaleB.size()`，方向为 `cudaMemcpyDeviceToHost`。 [ada_fp8_blockwise.cu 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L195)

<a id="args-99b9b84271a020"></a> `Pair`：目标为 `d_keys.d_buffers[d_keys.selector]`，源为 `h_keys`，字节为 `sizeof(float) * num_items`，方向为 `cudaMemcpyHostToDevice`。 [example_device_radix_sort.cu 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_radix_sort.cu#L155)

<a id="args-3c016c24ef0b55"></a> `Pair`：目标为 `d_values.d_buffers[d_values.selector]`，源为 `h_values`，字节为 `sizeof(int) * num_items`，方向为 `cudaMemcpyHostToDevice`。 [example_device_radix_sort.cu 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_radix_sort.cu#L157)

<a id="args-117245f497d85a"></a> `PipelineTest`：目标为 `d_workerCount`，源为 `h_workerCount`，字节为 `array_size * sizeof(int)`，方向为 `cudaMemcpyHostToDevice`。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu 第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L250)

<a id="args-0f563735007c0a"></a> `PipelineTest`：目标为 `h_workerCount`，源为 `d_workerCount`，字节为 `array_size * sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L267)

<a id="args-272e3511e0f0ed"></a> `Result`：目标为 `h_cycles.data()`，源为 `d_cycles`，字节为 `h_cycles.size() * sizeof(h_cycles[0])`，方向为 `cudaMemcpyDeviceToHost`。 [gpu_pipe_microbench.cu 第 449 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L449)

<a id="args-59974cf79f1dd9"></a> `SingleWriteTest`：目标为 `&end_time_cpu`，源为 `end_time_ptr`，字节为 `sizeof(unsigned long long)`，方向为 `cudaMemcpyDeviceToHost`。 [single_write_test.cu 第 334 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L334)

<a id="args-5fd1daf31ddb24"></a> `SingleWriteTest`：目标为 `&start_time_cpu`，源为 `start_time_ptr`，字节为 `sizeof(unsigned long long)`，方向为 `cudaMemcpyDeviceToHost`。 [single_write_test.cu 第 332 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L332)

<a id="args-55a470edab713a"></a> `SingleWriteTest, MultipleWorkersPut`：目标为 `received.data()`，源为 `static_cast<void *>(dst_buffers[worker_id][0])`，字节为 `size`，方向为 `cudaMemcpyDeviceToHost`。 [single_write_test.cu 第 482 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L482)

<a id="args-ba1f03084c2bda"></a> `SingleWriteTest, MultipleWorkersPut`：目标为 `static_cast<void *>(src_buffers[worker_id][0])`，源为 `patterns[worker_id].data()`，字节为 `size`，方向为 `cudaMemcpyHostToDevice`。 [single_write_test.cu 第 442 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L442)

<a id="args-3c2d9ffd27ac2e"></a> `SingleWriteTest, SingleWorkerPut`：目标为 `&dst_data`，源为 `static_cast<uint32_t *>(static_cast<void *>(dst_buffers[0]))`，字节为 `sizeof(uint32_t)`，方向为 `cudaMemcpyDeviceToHost`。 [single_write_test.cu 第 412 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L412)

<a id="args-638dcc60c6e9ad"></a> `SingleWriteTest, SingleWorkerPut`：目标为 `src_data`，源为 `&pattern`，字节为 `sizeof(pattern)`，方向为 `cudaMemcpyHostToDevice`。 [single_write_test.cu 第 387 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L387)

<a id="args-84c819082d58e5"></a> `SingleWriteTest, SingleWorkerPutGap`：目标为 `&dst_data`，源为 `static_cast<uint32_t *>(static_cast<void *>(dst_buffers[0]))`，字节为 `sizeof(uint32_t)`，方向为 `cudaMemcpyDeviceToHost`。 [single_write_test.cu 第 543 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L543)

<a id="args-aa4c649fb57fab"></a> `SingleWriteTest, SingleWorkerPutGap`：目标为 `src_data`，源为 `&pattern`，字节为 `sizeof(pattern)`，方向为 `cudaMemcpyHostToDevice`。 [single_write_test.cu 第 514 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L514)

<a id="args-c9d97233ff6f33"></a> `TestbedPlanarComplex`：目标为 `tensor.ptr_imag + idx`，源为 `&ptr_imag`，字节为 `sizeof(void *)`，方向为 `cudaMemcpyHostToDevice`。 [planar_complex_array.cu 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/11_planar_complex_array/planar_complex_array.cu#L344)

<a id="args-733b8749e75eab"></a> `TestbedPlanarComplex`：目标为 `tensor.ptr_real + idx`，源为 `&ptr_real`，字节为 `sizeof(void *)`，方向为 `cudaMemcpyHostToDevice`。 [planar_complex_array.cu 第 334 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/11_planar_complex_array/planar_complex_array.cu#L334)

<a id="args-4bd17234203556"></a> `Transform_FloatingPointTypes_Fixture_Tag`：目标为 `output.data()`，源为 `static_cast<void*>(output_ptr.ptr)`，字节为 `sizeof(T) * num_items`，方向为 `cudaMemcpyDeviceToHost`。 [test_transform.cpp 第 772 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_transform.cpp#L772)

<a id="args-3a00d9a8dd2fc4"></a> `UpdateFusionArgs`：目标为 `this->layout_SFA_device.data()`，源为 `layout_SFA_host.data()`，字节为 `sizeof(typename CollectiveMainloop::InternalLayoutSFA) * num_groups`，方向为 `cudaMemcpyHostToDevice`。 [grouped_gemm_operation_3x.hpp 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L634)

<a id="args-3c56e05d572010"></a> `UpdateFusionArgs`：目标为 `this->layout_SFB_device.data()`，源为 `layout_SFB_host.data()`，字节为 `sizeof(typename CollectiveMainloop::InternalLayoutSFB) * num_groups`，方向为 `cudaMemcpyHostToDevice`。 [grouped_gemm_operation_3x.hpp 第 639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L639)

<a id="args-a439b82a6ace28"></a> `ValidationResult`：目标为 `combined_data`，源为 `co_data`，字节为 `output_size * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_bench.cu 第 885 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L885)

<a id="args-af5543ad4730d9"></a> `ValidationResult`：目标为 `recv_data`，源为 `output0_data`，字节为 `recv_size * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_bench.cu 第 718 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L718)

<a id="args-c24b61da19b093"></a> `ValidationResult`：目标为 `recv_data`，源为 `output0_data_ll`，字节为 `total_size * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_bench.cu 第 612 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L612)

<a id="args-40529643cade95"></a> `ValidationResult`：目标为 `recv_topk_idx`，源为 `output2_data`，字节为 `static_cast<size_t>(buf_rows) * top_k * sizeof(int64_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_bench.cu 第 725 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L725)

<a id="args-0c9f14a0cbb7c8"></a> `ValidationResult`：目标为 `tokens_per_expert`，源为 `local0_data`，字节为 `num_local_experts * sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_bench.cu 第 618 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L618)

<a id="args-636046da799044"></a> `ValidationResult`：目标为 `topk_weights_host`，源为 `tw_data_ll`，字节为 `num_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_bench.cu 第 892 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L892)

[返回cudaMemcpy 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
