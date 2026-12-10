# cudaEventElapsedTime · 调用时的参数与作用域（1）

取两个已记录事件之间的毫秒，须先确保结束事件已完成。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b77a60d2fde839"></a> 调用未传显式数据参数。 [91_fp4_gemv.cu 第 511 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L511)

<a id="args-8d3b7644fc84bd"></a> 输出毫秒为 `&_event_time_ ##tag`，起始事件为 `_event_start_ ##tag`，结束事件为 `_event_end_ ##tag`。 [utils.h 第 44 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L44)

<a id="args-94c68e283c1ebc"></a> 输出毫秒为 `&annotated_time`，起始事件为 `start`，结束事件为 `stop`。 [annotated_ptr_bench.pass.cpp 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L129)

<a id="args-7c65295527e2bb"></a> 输出毫秒为 `&avg_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [gpu_timer.cpp 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/gpu_timer.cpp#L111)

<a id="args-c26f0c2f3671c5"></a> 输出毫秒为 `&elapsed`，起始事件为 `start`，结束事件为 `stop`。 [timing_with_fences.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/utility/timing_with_fences.cu#L69)

<a id="args-829c8e3822083e"></a> 输出毫秒为 `&elapsedTime`，起始事件为 `start`，结束事件为 `stop`。 [jacobi.cu 第 151 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/jacobi.cu#L151)

<a id="args-e410fc4c6da39c"></a> 输出毫秒为 `&elapsed_ms`，起始事件为 `start`，结束事件为 `stop`。 [launch_vs_parallelfor.cu 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stress/launch_vs_parallelfor.cu#L127)

<a id="args-bb1d2f37138dde"></a> 输出毫秒为 `&milliseconds`，起始事件为 `start`，结束事件为 `stop`。 [ampere_gather_scatter_conv.cu 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L158)

<a id="args-d9c367a26bbbe8"></a> 输出毫秒为 `&ms`，起始事件为 `start`，结束事件为 `stop`。 [scan.cu 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/scan.cu#L183)

<a id="args-384e29b903946f"></a> 输出毫秒为 `&ms`，起始事件为 `start_event`，结束事件为 `end_event`。 [testbed_gemv.h 第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L264)

<a id="args-d61e51eff7ac27"></a> 输出毫秒为 `&msec`，起始事件为 `start`，结束事件为 `end`。 [utils.h 第 37 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L37)

<a id="args-2d5241e74f5766"></a> 输出毫秒为 `&time`，起始事件为 `start`，结束事件为 `stop`。 [relu.cu 第 156 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L156)

<a id="args-8a7dd93990f618"></a> `B2bFusedConv2dRun`：输出毫秒为 `&conv2dTime`，起始事件为 `start`，结束事件为 `stop`。 [b2b_conv2d_run.h 第 602 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L602)

<a id="args-360904b0edb7b1"></a> `B2bFusedGemmRun`：输出毫秒为 `&gemmTime`，起始事件为 `start`，结束事件为 `stop`。 [b2b_gemm_run.h 第 642 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L642)

<a id="args-4cb8db5ccc4843"></a> `B2bFusedGroupedGemmRun`：输出毫秒为 `&gemmTime`，起始事件为 `start`，结束事件为 `stop`。 [b2b_grouped_gemm_run.h 第 339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L339)

<a id="args-0eb21e21ae67be"></a> `B2bInterleavedFusedConv2dRun`：输出毫秒为 `&conv2dTime`，起始事件为 `start`，结束事件为 `stop`。 [b2b_interleaved_conv2d_run.h 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L628)

<a id="args-72d4615aac2e83"></a> `B2bInterleavedFusedGemmRun`：输出毫秒为 `&gemmTime`，起始事件为 `start`，结束事件为 `stop`。 [b2b_interleaved_gemm_run.h 第 676 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L676)

<a id="args-440f938eee2297"></a> `B2bInterleavedNonFusedConv2dRun`：输出毫秒为 `&conv2d0Time`，起始事件为 `start`，结束事件为 `stop1`。 [b2b_interleaved_conv2d_run.h 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L289)

<a id="args-607ef8637e7db6"></a> `B2bInterleavedNonFusedConv2dRun`：输出毫秒为 `&conv2d1Time`，起始事件为 `stop1`，结束事件为 `stop2`。 [b2b_interleaved_conv2d_run.h 第 290 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L290)

<a id="args-2dbe623e6e8264"></a> `B2bInterleavedNonFusedConv2dRun`：输出毫秒为 `&totalTime`，起始事件为 `start`，结束事件为 `stop2`。 [b2b_interleaved_conv2d_run.h 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L291)

<a id="args-7de21d2bd9339d"></a> `B2bInterleavedNonFusedGemmRun`：输出毫秒为 `&gemm0Time`，起始事件为 `start`，结束事件为 `stop1`。 [b2b_interleaved_gemm_run.h 第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L301)

<a id="args-362436dbffba61"></a> `B2bInterleavedNonFusedGemmRun`：输出毫秒为 `&gemm1Time`，起始事件为 `stop1`，结束事件为 `stop2`。 [b2b_interleaved_gemm_run.h 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L302)

<a id="args-315881a3903474"></a> `B2bInterleavedNonFusedGemmRun`：输出毫秒为 `&totalTime`，起始事件为 `start`，结束事件为 `stop2`。 [b2b_interleaved_gemm_run.h 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L303)

<a id="args-99838dbe4b435d"></a> `B2bNonFusedConv2dRun`：输出毫秒为 `&conv2d0Time`，起始事件为 `start`，结束事件为 `stop1`。 [b2b_conv2d_run.h 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L279)

<a id="args-0c4c300737cc7a"></a> `B2bNonFusedConv2dRun`：输出毫秒为 `&conv2d1Time`，起始事件为 `stop1`，结束事件为 `stop2`。 [b2b_conv2d_run.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L280)

<a id="args-930bf41a1cbc9f"></a> `B2bNonFusedConv2dRun`：输出毫秒为 `&totalTime`，起始事件为 `start`，结束事件为 `stop2`。 [b2b_conv2d_run.h 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L281)

<a id="args-7fe5344cb35ce4"></a> `B2bNonFusedGemmRun`：输出毫秒为 `&gemm0Time`，起始事件为 `start`，结束事件为 `stop1`。 [b2b_gemm_run.h 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L287)

<a id="args-10ae92e622bfe4"></a> `B2bNonFusedGemmRun`：输出毫秒为 `&gemm1Time`，起始事件为 `stop1`，结束事件为 `stop2`。 [b2b_gemm_run.h 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L288)

<a id="args-2fdb70cb859527"></a> `B2bNonFusedGemmRun`：输出毫秒为 `&totalTime`，起始事件为 `start`，结束事件为 `stop2`。 [b2b_gemm_run.h 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L289)

<a id="args-32a9d9d3fdfee0"></a> `BwdRunner`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [88_hopper_fmha.cu 第 849 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L849)

<a id="args-26479ee8e68ce5"></a> `CudaRAII`：输出毫秒为 `time`，起始事件为 `cuda_raii.start`，结束事件为 `cuda_raii.stop`。 [testbed_sparse_gemm_compressor.hpp 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L373)

<a id="args-b13cf4de062ebc"></a> `DefaultKernel`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [fused_multi_head_attention_backward.cu 第 275 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L275)

<a id="args-bb5573f9821e33"></a> `DeviceBuffer`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [77_blackwell_fmha.cu 第 846 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L846)

<a id="args-fe92432718002a"></a> `DistGpuTimer`：输出毫秒为 `&elapsed`，起始事件为 `_start[device]`，结束事件为 `_stop[device]`。 [dist_gemm_helpers.h 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L117)

<a id="args-258cabc61ce01d"></a> `DualFusedGemmRun`：输出毫秒为 `&gemmTime`，起始事件为 `start`，结束事件为 `stop`。 [dual_gemm_run.h 第 782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L782)

<a id="args-a992d529b047d8"></a> `ExampleRunner`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [77_blackwell_fmha_gen.cu 第 627 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L627)

<a id="args-ad3d8e5cd67abf"></a> `FwdRunner`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [88_hopper_fmha.cu 第 489 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L489)

<a id="args-98cac4f520d04d"></a> `GPU_Clock`：输出毫秒为 `&time`，起始事件为 `start_`，结束事件为 `stop_`。 [GPU_Clock.hpp 第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/GPU_Clock.hpp#L57)

<a id="args-47388e24fefc07"></a> `GQATester`：输出毫秒为 `&total_time_ms`，起始事件为 `start_event`，结束事件为 `stop_event`。 [tgv_gqa.cu 第 830 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L830)

<a id="args-c3d8ed22c7635a"></a> `GpuTimer`：输出毫秒为 `&elapsed`，起始事件为 `_start`，结束事件为 `_stop`。 [helper.h 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L110)

<a id="args-7f36561640a5cf"></a> `GpuTimer`：输出毫秒为 `&elapsed`，起始事件为 `start`，结束事件为 `stop`。 [test_util.h 第 1424 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1424)

<a id="args-78b06e73b64e01"></a> `GroupedMixedDtypeOptions`：输出毫秒为 `&milliseconds`，起始事件为 `start`，结束事件为 `stop`。 [grouped_mixed_dtype_utils.hpp 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L178)

<a id="args-d454669f415a18"></a> `MixedDtypeResult`：输出毫秒为 `&milliseconds`，起始事件为 `start`，结束事件为 `stop`。 [mixed_dtype_utils.hpp 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/mixed_dtype_utils.hpp#L161)

<a id="args-c6cf37dccefe00"></a> `NonFusedDualGemmRun`：输出毫秒为 `&gemm0Time`，起始事件为 `start`，结束事件为 `stop1`。 [dual_gemm_run.h 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L373)

<a id="args-dc976d388f8722"></a> `NonFusedDualGemmRun`：输出毫秒为 `&gemm1Time`，起始事件为 `stop1`，结束事件为 `stop2`。 [dual_gemm_run.h 第 374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L374)

<a id="args-437da35f9d9a09"></a> `NonFusedDualGemmRun`：输出毫秒为 `&totalTime`，起始事件为 `start`，结束事件为 `stop2`。 [dual_gemm_run.h 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L375)

<a id="args-abf3d6fdc3171f"></a> `Options`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [quaternion_gemm.cu 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L375)

<a id="args-a0a358212a9bd2"></a> `PairedBenchResult`：输出毫秒为 `&combine_times[i]`，起始事件为 `combine_start[i]`，结束事件为 `combine_end[i]`。 [ep_bench.cu 第 1134 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1134)

<a id="args-37c81c63a8dfd8"></a> `PairedBenchResult`：输出毫秒为 `&dispatch_times[i]`，起始事件为 `dispatch_start[i]`，结束事件为 `dispatch_end[i]`。 [ep_bench.cu 第 1133 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1133)

<a id="args-454f62ef47b0c4"></a> `PairedBenchResult`：输出毫秒为 `&total_times[i]`，起始事件为 `dispatch_start[i]`，结束事件为 `combine_end[i]`。 [ep_bench.cu 第 1135 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1135)

<a id="args-666a740f6684c7"></a> `PipelineTest`：输出毫秒为 `&elapsed_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [pipeline_tma_async.cu 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L259)

<a id="args-de7125d30ba3eb"></a> `Result`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [30_wgrad_split_k.cu 第 671 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L671)

<a id="args-306978e824524f"></a> `Runner`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [77_blackwell_mla.cu 第 627 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L627)

<a id="args-c19bf3099f0c35"></a> `TestBed`：输出毫秒为 `&runtime_ms`，起始事件为 `start`，结束事件为 `end`。 [111_hopper_ssd.cu 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L501)

<a id="args-82755ea9ae5697"></a> `Testbed`：输出毫秒为 `&elapsed_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [gemm_softmax.cu 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L646)

<a id="args-ea62b96dcc8908"></a> `Testbed`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [ell_block_sparse_gemm.cu 第 605 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L605)

<a id="args-35ade047ed2a1f"></a> `Testbed`：输出毫秒为 `&runtime_total_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [gemm_permute.cu 第 756 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L756)

<a id="args-069b7c8fac1e3f"></a> `TestbedAttention`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [fused_multihead_attention_fixed_seqlen.cu 第 965 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L965)

<a id="args-2a64747ab93315"></a> `TestbedBatched`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [gemm_grouped.cu 第 1115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1115)

<a id="args-f2f4384cd8b9b9"></a> `TestbedConventional`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [syr2k_grouped.cu 第 991 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L991)

<a id="args-521f283793ad9f"></a> `TestbedGemmWithBroadcast`：输出毫秒为 `&elapsed_time`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [testbed_gemm_with_broadcast.h 第 567 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L567)

<a id="args-1beabc033b0f78"></a> `TestbedGemmWithReduction`：输出毫秒为 `&elapsed_time`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [testbed_gemm_with_reduction.h 第 540 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L540)

<a id="args-21c52214517eec"></a> `TestbedGemvFp4SFDBase`：输出毫秒为 `&elapsed_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [91_fp4_gemv.cu 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L508)

<a id="args-58c0909be6ae47"></a> `TestbedGrouped`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [gemm_grouped.cu 第 1377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1377)

<a id="args-7682ef5f18f4b2"></a> `TestbedPlanarComplex`：输出毫秒为 `&runtime_ms`，起始事件为 `events[0]`，结束事件为 `events[1]`。 [planar_complex.cu 第 413 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L413)

[返回cudaEventElapsedTime 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
