# cudaEventCreate · 调用时的参数与作用域（1）

创建可记录的 CUDA 事件；单独创建不启动或结束计时。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6b83e7c1889513"></a> 调用未传显式数据参数。 [ada_fp8_gemm.cu 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L702)

<a id="args-90229954a00b4e"></a> 事件句柄地址为 `& _event_end_ ##tag`。 [utils.h 第 38 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L38)

<a id="args-394893e332ae96"></a> 事件句柄地址为 `& _event_start_ ##tag`。 [utils.h 第 37 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L37)

<a id="args-fa1e28b55c3329"></a> 事件句柄地址为 `&end`。 [utils.h 第 27 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L27)

<a id="args-2863881ad818b8"></a> 事件句柄地址为 `&end_event`。 [testbed_gemv.h 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L193)

<a id="args-e47ba1e22cf299"></a> 事件句柄地址为 `&ev`。 [event_smoke.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L35)

<a id="args-7a1e0d9dbbbd26"></a> 事件句柄地址为 `&event`。 [gpu_timer.cpp 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/gpu_timer.cpp#L50)

<a id="args-d0a37c088bf331"></a> 事件句柄地址为 `&start`。 [ampere_gather_scatter_conv.cu 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L136)

<a id="args-f1a0a8da1f1b32"></a> 事件句柄地址为 `&start_event`。 [testbed_gemv.h 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L190)

<a id="args-bb59865b11d7b4"></a> 事件句柄地址为 `&stop`。 [ampere_gather_scatter_conv.cu 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L137)

<a id="args-90e833e152fd21"></a> `B2bFusedConv2dRun`：事件句柄地址为 `&start`。 [b2b_conv2d_run.h 第 587 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L587)

<a id="args-4cac665b357e4d"></a> `B2bFusedConv2dRun`：事件句柄地址为 `&stop`。 [b2b_conv2d_run.h 第 588 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L588)

<a id="args-04e2cb8cb606ec"></a> `B2bFusedGemmRun`：事件句柄地址为 `&start`。 [b2b_gemm_run.h 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L628)

<a id="args-e8a2064f2a9dc6"></a> `B2bFusedGemmRun`：事件句柄地址为 `&stop`。 [b2b_gemm_run.h 第 629 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L629)

<a id="args-5c3436f4485a57"></a> `B2bFusedGroupedGemmRun`：事件句柄地址为 `&start`。 [b2b_grouped_gemm_run.h 第 326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L326)

<a id="args-aeb786f3695c85"></a> `B2bFusedGroupedGemmRun`：事件句柄地址为 `&stop`。 [b2b_grouped_gemm_run.h 第 327 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L327)

<a id="args-aee74a5a7c4bcf"></a> `B2bInterleavedFusedConv2dRun`：事件句柄地址为 `&start`。 [b2b_interleaved_conv2d_run.h 第 613 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L613)

<a id="args-045c361ec0579f"></a> `B2bInterleavedFusedConv2dRun`：事件句柄地址为 `&stop`。 [b2b_interleaved_conv2d_run.h 第 614 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L614)

<a id="args-e1aae34c22ca72"></a> `B2bInterleavedFusedGemmRun`：事件句柄地址为 `&start`。 [b2b_interleaved_gemm_run.h 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L662)

<a id="args-20a3605c88718c"></a> `B2bInterleavedFusedGemmRun`：事件句柄地址为 `&stop`。 [b2b_interleaved_gemm_run.h 第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L663)

<a id="args-37b1861d4d36a0"></a> `B2bInterleavedNonFusedConv2dRun`：事件句柄地址为 `&start`。 [b2b_interleaved_conv2d_run.h 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L267)

<a id="args-20f9feb74f503e"></a> `B2bInterleavedNonFusedConv2dRun`：事件句柄地址为 `&stop1`。 [b2b_interleaved_conv2d_run.h 第 268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L268)

<a id="args-9f1992b1bba2be"></a> `B2bInterleavedNonFusedConv2dRun`：事件句柄地址为 `&stop2`。 [b2b_interleaved_conv2d_run.h 第 269 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L269)

<a id="args-fbb990812f34ac"></a> `B2bInterleavedNonFusedGemmRun`：事件句柄地址为 `&start`。 [b2b_interleaved_gemm_run.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L280)

<a id="args-1441552d7a1c29"></a> `B2bInterleavedNonFusedGemmRun`：事件句柄地址为 `&stop1`。 [b2b_interleaved_gemm_run.h 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L281)

<a id="args-4187a877220b99"></a> `B2bInterleavedNonFusedGemmRun`：事件句柄地址为 `&stop2`。 [b2b_interleaved_gemm_run.h 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L282)

<a id="args-2a75a2176e22d2"></a> `B2bNonFusedConv2dRun`：事件句柄地址为 `&start`。 [b2b_conv2d_run.h 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L257)

<a id="args-30b887366474eb"></a> `B2bNonFusedConv2dRun`：事件句柄地址为 `&stop1`。 [b2b_conv2d_run.h 第 258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L258)

<a id="args-ec687799ce3266"></a> `B2bNonFusedConv2dRun`：事件句柄地址为 `&stop2`。 [b2b_conv2d_run.h 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L259)

<a id="args-42bad80f765a16"></a> `B2bNonFusedGemmRun`：事件句柄地址为 `&start`。 [b2b_gemm_run.h 第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L266)

<a id="args-29e7dfaa40c70c"></a> `B2bNonFusedGemmRun`：事件句柄地址为 `&stop1`。 [b2b_gemm_run.h 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L267)

<a id="args-2650402ae41d18"></a> `B2bNonFusedGemmRun`：事件句柄地址为 `&stop2`。 [b2b_gemm_run.h 第 268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L268)

<a id="args-ae5a1bc80c3b87"></a> `BwdRunner`：事件句柄地址为 `&event`。 [88_hopper_fmha.cu 第 806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L806)

<a id="args-95b592d341c210"></a> `CudaRAII`：事件句柄地址为 `&start`。 [testbed_sparse_gemm_compressor.hpp 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L207)

<a id="args-8895df55f80b87"></a> `CudaRAII`：事件句柄地址为 `&stop`。 [testbed_sparse_gemm_compressor.hpp 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L208)

<a id="args-c5f488cdaaf7f5"></a> `DefaultKernel`：事件句柄地址为 `&event`。 [fused_multi_head_attention_backward.cu 第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L265)

<a id="args-25e4627c61858b"></a> `DeviceBuffer`：事件句柄地址为 `&event`。 [77_blackwell_fmha.cu 第 795 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L795)

<a id="args-9be6c6e8decaba"></a> `DistGpuTimer`：事件句柄地址为 `&_start[device]`。 [dist_gemm_helpers.h 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L83)

<a id="args-ffe4fd99e40e6b"></a> `DistGpuTimer`：事件句柄地址为 `&_stop[device]`。 [dist_gemm_helpers.h 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L84)

<a id="args-0b5c5dc14d73fa"></a> `DualFusedGemmRun`：事件句柄地址为 `&start`。 [dual_gemm_run.h 第 769 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L769)

<a id="args-505266c12774af"></a> `DualFusedGemmRun`：事件句柄地址为 `&stop`。 [dual_gemm_run.h 第 770 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L770)

<a id="args-fdafe86b0bdb3c"></a> `ExampleRunner`：事件句柄地址为 `&event`。 [77_blackwell_fmha_gen.cu 第 580 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L580)

<a id="args-ce17de21d3ba1c"></a> `FwdRunner`：事件句柄地址为 `&event`。 [88_hopper_fmha.cu 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L446)

<a id="args-4c7ab4f59ef7a2"></a> `GPU_Clock`：事件句柄地址为 `&start_`。 [GPU_Clock.hpp 第 39 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/GPU_Clock.hpp#L39)

<a id="args-eb32426d01c41c"></a> `GPU_Clock`：事件句柄地址为 `&stop_`。 [GPU_Clock.hpp 第 40 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/GPU_Clock.hpp#L40)

<a id="args-194135c9b4cf6a"></a> `GQATester`：事件句柄地址为 `&start_event`。 [tgv_gqa.cu 第 817 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L817)

<a id="args-46fb8e3ad97492"></a> `GQATester`：事件句柄地址为 `&stop_event`。 [tgv_gqa.cu 第 818 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L818)

<a id="args-09af5ca11eec30"></a> `GpuTimer`：事件句柄地址为 `&_start`。 [helper.h 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L81)

<a id="args-b915a37f7105a8"></a> `GpuTimer`：事件句柄地址为 `&_stop`。 [helper.h 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L82)

<a id="args-a7eb902c0f834b"></a> `GpuTimer`：事件句柄地址为 `&start`。 [test_util.h 第 1400 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1400)

<a id="args-7c9287ee1943d3"></a> `GpuTimer`：事件句柄地址为 `&stop`。 [test_util.h 第 1401 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1401)

<a id="args-f124329300b73d"></a> `GroupedMixedDtypeOptions`：事件句柄地址为 `&start`。 [grouped_mixed_dtype_utils.hpp 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L164)

<a id="args-1c53c308dc34f5"></a> `GroupedMixedDtypeOptions`：事件句柄地址为 `&stop`。 [grouped_mixed_dtype_utils.hpp 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L165)

<a id="args-21586ea9f584d8"></a> `MixedDtypeResult`：事件句柄地址为 `&start`。 [mixed_dtype_utils.hpp 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/mixed_dtype_utils.hpp#L147)

<a id="args-7315a310b4434e"></a> `MixedDtypeResult`：事件句柄地址为 `&stop`。 [mixed_dtype_utils.hpp 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/mixed_dtype_utils.hpp#L148)

<a id="args-4d5cd456531833"></a> `NonFusedDualGemmRun`：事件句柄地址为 `&start`。 [dual_gemm_run.h 第 352 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L352)

<a id="args-66dbedf598ee45"></a> `NonFusedDualGemmRun`：事件句柄地址为 `&stop1`。 [dual_gemm_run.h 第 353 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L353)

<a id="args-b812bbc1f388c0"></a> `NonFusedDualGemmRun`：事件句柄地址为 `&stop2`。 [dual_gemm_run.h 第 354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L354)

<a id="args-ac3ac0b7214878"></a> `Options`：事件句柄地址为 `&event`。 [quaternion_gemm.cu 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L329)

<a id="args-5097abc5731640"></a> `PairedBenchResult`：事件句柄地址为 `&combine_end[i]`。 [ep_bench.cu 第 1108 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1108)

<a id="args-a57a072a220bc5"></a> `PairedBenchResult`：事件句柄地址为 `&combine_start[i]`。 [ep_bench.cu 第 1107 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1107)

<a id="args-8d4900282e2556"></a> `PairedBenchResult`：事件句柄地址为 `&dispatch_end[i]`。 [ep_bench.cu 第 1106 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1106)

<a id="args-812bce0e71defd"></a> `PairedBenchResult`：事件句柄地址为 `&dispatch_start[i]`。 [ep_bench.cu 第 1105 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L1105)

<a id="args-e6d0503cceb986"></a> `PipelineTest`：事件句柄地址为 `&event`。 [pipeline_tma_async.cu 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L211)

<a id="args-b589e824c36ac1"></a> `Result`：事件句柄地址为 `&event`。 [30_wgrad_split_k.cu 第 635 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L635)

[返回cudaEventCreate 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
