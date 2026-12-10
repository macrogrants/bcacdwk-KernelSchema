# cudaEventRecord · 调用时的参数与作用域（1）

计时／依赖事件排入指定流；时间位置在此前同流工作之后。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b6810b08f4892a"></a> 调用未传显式数据参数。 [91_fp4_gemv.cu 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L481)

<a id="args-7d64f246033104"></a> 事件为 `_event_end_ ##tag`。 [utils.h 第 42 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L42)

<a id="args-6cb416c5f7ba67"></a> 事件为 `_event_start_ ##tag`。 [utils.h 第 39 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L39)

<a id="args-9ea0a553e0778d"></a> 事件为 `ceEvent`，流（省略为默认流）为 `ceStream`。 [rma.cc 第 43 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma.cc#L43)

<a id="args-600df5c429d5ba"></a> 事件为 `ceEvent`，流（省略为默认流）为 `stream`。 [rma.cc 第 33 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma.cc#L33)

<a id="args-33e05abb369491"></a> 事件为 `end`。 [utils.h 第 32 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L32)

<a id="args-28d1f6233c8d07"></a> 事件为 `end_event`。 [testbed_gemv.h 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L254)

<a id="args-559588338ab79b"></a> 事件为 `start`。 [ampere_gather_scatter_conv.cu 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L148)

<a id="args-7ae6d69b70bf11"></a> 事件为 `start`，流（省略为默认流）为 `0`。 [relu.cu 第 148 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L148)

<a id="args-5940d8e91c38e1"></a> 事件为 `start`，流（省略为默认流）为 `ctx.fence()`。 [scan.cu 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/scan.cu#L131)

<a id="args-78fd45f4602aef"></a> 事件为 `start_event`。 [testbed_gemv.h 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L196)

<a id="args-a12e5d4d187f11"></a> 事件为 `stop`。 [ampere_gather_scatter_conv.cu 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L154)

<a id="args-e8e5c5aae07fc4"></a> 事件为 `stop`，流（省略为默认流）为 `0`。 [relu.cu 第 154 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L154)

<a id="args-fb8a5b83611631"></a> 事件为 `stop`，流（省略为默认流）为 `ctx.fence()`。 [scan.cu 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/scan.cu#L178)

<a id="args-be40528090f467"></a> `B2bFusedConv2dRun`：事件为 `start`。 [b2b_conv2d_run.h 第 590 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L590)

<a id="args-17e18cbce1a688"></a> `B2bFusedConv2dRun`：事件为 `stop`。 [b2b_conv2d_run.h 第 599 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L599)

<a id="args-68c8528e9e0c73"></a> `B2bFusedGemmRun`：事件为 `start`。 [b2b_gemm_run.h 第 631 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L631)

<a id="args-6fd4b6ad88b4c5"></a> `B2bFusedGemmRun`：事件为 `stop`。 [b2b_gemm_run.h 第 639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L639)

<a id="args-f3dc949ce279a6"></a> `B2bFusedGroupedGemmRun`：事件为 `start`。 [b2b_grouped_gemm_run.h 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L329)

<a id="args-a98a5e72d4566a"></a> `B2bFusedGroupedGemmRun`：事件为 `stop`。 [b2b_grouped_gemm_run.h 第 336 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L336)

<a id="args-a303a8394bf7ad"></a> `B2bInterleavedFusedConv2dRun`：事件为 `start`。 [b2b_interleaved_conv2d_run.h 第 616 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L616)

<a id="args-4c2bda85732853"></a> `B2bInterleavedFusedConv2dRun`：事件为 `stop`。 [b2b_interleaved_conv2d_run.h 第 625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L625)

<a id="args-c90a1e2bb5990d"></a> `B2bInterleavedFusedGemmRun`：事件为 `start`。 [b2b_interleaved_gemm_run.h 第 665 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L665)

<a id="args-165e307d503df4"></a> `B2bInterleavedFusedGemmRun`：事件为 `stop`。 [b2b_interleaved_gemm_run.h 第 673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L673)

<a id="args-ae0774fa5500c4"></a> `B2bInterleavedNonFusedConv2dRun`：事件为 `start`。 [b2b_interleaved_conv2d_run.h 第 271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L271)

<a id="args-af093927e371ed"></a> `B2bInterleavedNonFusedConv2dRun`：事件为 `stop1`。 [b2b_interleaved_conv2d_run.h 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L279)

<a id="args-5835789924b25a"></a> `B2bInterleavedNonFusedConv2dRun`：事件为 `stop2`。 [b2b_interleaved_conv2d_run.h 第 286 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L286)

<a id="args-2bf306246c6e3c"></a> `B2bInterleavedNonFusedGemmRun`：事件为 `start`。 [b2b_interleaved_gemm_run.h 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L284)

<a id="args-8cdce30f2119a8"></a> `B2bInterleavedNonFusedGemmRun`：事件为 `stop1`。 [b2b_interleaved_gemm_run.h 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L291)

<a id="args-bac624dfb1b16f"></a> `B2bInterleavedNonFusedGemmRun`：事件为 `stop2`。 [b2b_interleaved_gemm_run.h 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_gemm_run.h#L298)

<a id="args-22d59a3ccb795d"></a> `B2bNonFusedConv2dRun`：事件为 `start`。 [b2b_conv2d_run.h 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L261)

<a id="args-d600c12ff19beb"></a> `B2bNonFusedConv2dRun`：事件为 `stop1`。 [b2b_conv2d_run.h 第 269 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L269)

<a id="args-5a11911cef0112"></a> `B2bNonFusedConv2dRun`：事件为 `stop2`。 [b2b_conv2d_run.h 第 276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L276)

<a id="args-96ce3acf3e253b"></a> `B2bNonFusedGemmRun`：事件为 `start`。 [b2b_gemm_run.h 第 270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L270)

<a id="args-7df1cf69e89132"></a> `B2bNonFusedGemmRun`：事件为 `stop1`。 [b2b_gemm_run.h 第 277 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L277)

<a id="args-edbf6fb7149d2b"></a> `B2bNonFusedGemmRun`：事件为 `stop2`。 [b2b_gemm_run.h 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_gemm_run.h#L284)

<a id="args-2a39c0253e50ba"></a> `BwdRunner`：事件为 `events[0]`。 [88_hopper_fmha.cu 第 814 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L814)

<a id="args-879452916e960a"></a> `BwdRunner`：事件为 `events[1]`。 [88_hopper_fmha.cu 第 834 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L834)

<a id="args-619bd29397fce7"></a> `CudaRAII`：事件为 `cuda_raii.start`，流（省略为默认流）为 `cuda_raii.stream`。 [testbed_sparse_gemm_compressor.hpp 第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L362)

<a id="args-ca275bfc9fb4a5"></a> `CudaRAII`：事件为 `cuda_raii.stop`，流（省略为默认流）为 `cuda_raii.stream`。 [testbed_sparse_gemm_compressor.hpp 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L369)

<a id="args-18a0685995abee"></a> `DefaultKernel`：事件为 `events[0]`。 [fused_multi_head_attention_backward.cu 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L267)

<a id="args-8dbf287bb54588"></a> `DefaultKernel`：事件为 `events[1]`。 [fused_multi_head_attention_backward.cu 第 271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L271)

<a id="args-adf22b7dc976eb"></a> `DeviceBuffer`：事件为 `events[0]`。 [77_blackwell_fmha.cu 第 803 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L803)

<a id="args-213d8414604ee3"></a> `DeviceBuffer`：事件为 `events[1]`。 [77_blackwell_fmha.cu 第 831 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L831)

<a id="args-39959593456ea2"></a> `DistGpuTimer`：事件为 `_start[device]`，流（省略为默认流）为 `stream`。 [dist_gemm_helpers.h 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L103)

<a id="args-92f0fb816bce4b"></a> `DistGpuTimer`：事件为 `_stop[device]`，流（省略为默认流）为 `stream`。 [dist_gemm_helpers.h 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L109)

<a id="args-44cbe4066b63c1"></a> `DualFusedGemmRun`：事件为 `start`。 [dual_gemm_run.h 第 772 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L772)

<a id="args-3b4f5f8ee3f059"></a> `DualFusedGemmRun`：事件为 `stop`。 [dual_gemm_run.h 第 779 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L779)

<a id="args-963c800ebfd089"></a> `ExampleRunner`：事件为 `events[0]`。 [77_blackwell_fmha_gen.cu 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L594)

<a id="args-69f1aac5103326"></a> `ExampleRunner`：事件为 `events[1]`。 [77_blackwell_fmha_gen.cu 第 608 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L608)

<a id="args-8fd5b671ed12c5"></a> `FwdRunner`：事件为 `events[0]`。 [88_hopper_fmha.cu 第 454 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L454)

<a id="args-29e937ff56ca74"></a> `FwdRunner`：事件为 `events[1]`。 [88_hopper_fmha.cu 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L474)

<a id="args-616ed9d908e317"></a> `GPU_Clock`：事件为 `start_`。 [GPU_Clock.hpp 第 41 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/GPU_Clock.hpp#L41)

<a id="args-f93ff78060a01d"></a> `GPU_Clock`：事件为 `stop_`。 [GPU_Clock.hpp 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/GPU_Clock.hpp#L54)

<a id="args-e1d6e6f669c1a2"></a> `GQATester`：事件为 `start_event`，流（省略为默认流）为 `stream`。 [tgv_gqa.cu 第 821 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L821)

<a id="args-a668c8ad69545d"></a> `GQATester`：事件为 `stop_event`，流（省略为默认流）为 `stream`。 [tgv_gqa.cu 第 823 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cu#L823)

<a id="args-a97d8862a0261a"></a> `GpuTimer`：事件为 `_start`，流（省略为默认流）为 `_stream_id`。 [helper.h 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L96)

<a id="args-de34655557398d"></a> `GpuTimer`：事件为 `_stop`，流（省略为默认流）为 `_stream_id`。 [helper.h 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/helper.h#L102)

<a id="args-ee67125d1c8d71"></a> `GpuTimer`：事件为 `start`，流（省略为默认流）为 `0`。 [test_util.h 第 1412 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1412)

<a id="args-d7a7367cddfcbd"></a> `GpuTimer`：事件为 `stop`，流（省略为默认流）为 `0`。 [test_util.h 第 1417 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1417)

<a id="args-ed4ae48fb690e6"></a> `GroupedMixedDtypeOptions`：事件为 `start`。 [grouped_mixed_dtype_utils.hpp 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L171)

<a id="args-c91830a578d7fd"></a> `GroupedMixedDtypeOptions`：事件为 `stop`。 [grouped_mixed_dtype_utils.hpp 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L173)

<a id="args-6fd665bb3e58dc"></a> `MixedDtypeResult`：事件为 `start`。 [mixed_dtype_utils.hpp 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/mixed_dtype_utils.hpp#L154)

<a id="args-ccdf64a8268ae1"></a> `MixedDtypeResult`：事件为 `stop`。 [mixed_dtype_utils.hpp 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/mixed_dtype_utils.hpp#L156)

<a id="args-54b03cf0158d68"></a> `NonFusedDualGemmRun`：事件为 `start`。 [dual_gemm_run.h 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm_run.h#L356)

[返回cudaEventRecord 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
