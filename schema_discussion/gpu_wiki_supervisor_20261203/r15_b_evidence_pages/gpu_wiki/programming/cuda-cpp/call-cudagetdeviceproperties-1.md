# cudaGetDeviceProperties · 调用时的参数与作用域（1）

查询指定 device 实例的属性；离线编译 target 与这次查询的对象分开核。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5575ffc04eb9b6"></a> 调用未传显式数据参数。 [handle.cu 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/handle.cu#L67)

<a id="args-de31aadc3e0584"></a> 属性结果为 `&deviceProp`，device ordinal为 `*device`。 [testframework.cu 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/cuda/testframework.cu#L182)

<a id="args-bacf40dfc9b0e6"></a> 属性结果为 `&deviceProp`，device ordinal为 `0`。 [test_histogram.cpp 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_histogram.cpp#L45)

<a id="args-104dbccdc9bbf7"></a> 属性结果为 `&deviceProp`，device ordinal为 `GPUIndex`。 [MonteCarloMultiGPU.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarloMultiGPU.cu#L89)

<a id="args-ef74915c39268b"></a> 属性结果为 `&deviceProp`，device ordinal为 `current`。 [testframework.cu 第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/cuda/testframework.cu#L222)

<a id="args-2f4f9f32e05820"></a> 属性结果为 `&deviceProp`，device ordinal为 `dev`。 [testframework.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/cuda/testframework.cu#L45)

<a id="args-9ac994c6ec45ae"></a> 属性结果为 `&deviceProp`，device ordinal为 `i`。 [MonteCarloMultiGPU.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarloMultiGPU.cu#L72)

<a id="args-fef66acb530125"></a> 属性结果为 `&deviceProp`，device ordinal为 `optionSolver[i].device`。 [MonteCarloMultiGPU.cu 第 362 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarloMultiGPU.cu#L362)

<a id="args-181ee9ce9ad357"></a> 属性结果为 `&deviceProp`，device ordinal为 `plan->device`。 [MonteCarloMultiGPU.cu 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarloMultiGPU.cu#L118)

<a id="args-b735b312baaaac"></a> 属性结果为 `&deviceProp`，device ordinal为 `plan[i].device`。 [MonteCarloMultiGPU.cu 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarloMultiGPU.cu#L158)

<a id="args-52b822e6c668f0"></a> 属性结果为 `&deviceProperties`，device ordinal为 `cudaDeviceId`。 [filter_architecture.cpp 第 51 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/common/filter_architecture.cpp#L51)

<a id="args-d69d85dc44ed9b"></a> 属性结果为 `&device_`，device ordinal为 `device_idx_`。 [handle.cu 第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/handle.cu#L65)

<a id="args-f0b17201d9817f"></a> 属性结果为 `&device_prop`，device ordinal为 `device_id`。 [helper_cuda.hpp 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/helper_cuda.hpp#L50)

<a id="args-8fd5eeadd880ea"></a> 属性结果为 `&device_prop`，device ordinal为 `device_index`。 [flash_api_stable.cpp 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L58)

<a id="args-94d3b90450bdda"></a> 属性结果为 `&device_prop`，device ordinal为 `selected_device`。 [main.cu 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/getsm/main.cu#L20)

<a id="args-2f9f95fc6ab308"></a> 属性结果为 `&prop`，device ordinal为 `0`。 [cutlass_utilities.cu 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/01_cutlass_utilities/cutlass_utilities.cu#L341)

<a id="args-8e113ea4c894b6"></a> 属性结果为 `&prop`，device ordinal为 `dev`。 [utils.cc 第 21 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cc#L21)

<a id="args-2d019dbe467706"></a> 属性结果为 `&prop`，device ordinal为 `dev_id`。 [graph_real_oom.cu 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/graph_real_oom.cu#L23)

<a id="args-cb347671df2bfa"></a> 属性结果为 `&prop`，device ordinal为 `device_idx`。 [tensor_reduce.h 第 331 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_reduce.h#L331)

<a id="args-42724421186405"></a> 属性结果为 `&prop`，device ordinal为 `devices[i]`。 [main.cc 第 131 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/01_multiple_devices_single_process/main.cc#L131)

<a id="args-4273469fd0778a"></a> 属性结果为 `&prop`，device ordinal为 `idx`。 [options.cu 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/options.cu#L172)

<a id="args-0c1e6611332222"></a> 属性结果为 `&properties[device_index]`，device ordinal为 `device`。 [options.cu 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/options.cu#L98)

<a id="args-bf91456304f084"></a> 属性结果为 `&props`，device ordinal为 `0`。 [test_run.h 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/test_run.h#L63)

<a id="args-39525eae21f22d"></a> 属性结果为 `&props`，device ordinal为 `current_device_id`。 [55_hopper_mixed_dtype_gemm.cu 第 486 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L486)

<a id="args-de30654d084b20"></a> 属性结果为 `&props`，device ordinal为 `device`。 [options.cu 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/options.cu#L218)

<a id="args-95ec3e1b2a2644"></a> 属性结果为 `&props`，device ordinal为 `options.device`。 [113_hopper_grouped_gemm_fused_act.cu 第 635 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L635)

<a id="args-6508aff3ebfcc5"></a> 属性结果为 `&props`，device ordinal为 `q_fp4.device().device_id`。 [nvfp4_attention_sm120_binding.cu 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L231)

<a id="args-0a5445d67b1201"></a> `AllReduceFusionParams`：属性结果为 `&device_prop`，device ordinal为 `device_id`。 [fuse_allreduce_rmsnorm_low_latency.h 第 75 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L75)

<a id="args-6656b69486f288"></a> `Alpha`：属性结果为 `&props`，device ordinal为 `0`。 [sgemm_sm70.cu 第 420 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L420)

<a id="args-f7e1205f22740f"></a> `Alpha`：属性结果为 `&props`，device ordinal为 `current_device_id`。 [wgmma_sm90.cu 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L502)

<a id="args-a7341098065f29"></a> `BuildInformation`：属性结果为 `&deviceProp`，device ordinal为 `device_id`。 [algorithm_execution.h 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/algorithm_execution.h#L49)

<a id="args-26696d99b1ffe2"></a> `BwdRunner`：属性结果为 `&props`，device ordinal为 `0`。 [88_hopper_fmha.cu 第 1045 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L1045)

<a id="args-0df3f8953c21c0"></a> `CommandLineArgs`：属性结果为 `&deviceProp`，device ordinal为 `dev`。 [test_util.h 第 280 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L280)

<a id="args-76f2aed996065c"></a> `CopyFunctorWithManyRegisters`：属性结果为 `&prop`，device ordinal为 `current_device`。 [for_each.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/for_each.cu#L35)

<a id="args-36271d4810a5ea"></a> `DeviceBuffer`：属性结果为 `&props`，device ordinal为 `0`。 [77_blackwell_fmha.cu 第 1033 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L1033)

<a id="args-480f669b8c5af4"></a> `DeviceRuntime`：属性结果为 `&prop`，device ordinal为 `device_idx`。 [device_runtime.hpp 第 77 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/device_runtime.hpp#L77)

<a id="args-087562ffa3ec45"></a> `Engine`：属性结果为 `&props`，device ordinal为 `0`。 [111_hopper_ssd.cu 第 783 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L783)

<a id="args-8df400b4a142a3"></a> `ExampleRunner`：属性结果为 `&props`，device ordinal为 `0`。 [77_blackwell_fmha_gen.cu 第 719 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L719)

<a id="args-6e9c7c4b281444"></a> `FwdRunner`：属性结果为 `&props`，device ordinal为 `0`。 [77_blackwell_fmha.cu 第 868 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L868)

<a id="args-c401cfaa4af0b8"></a> `GemmTensorOp`：属性结果为 `&props`，device ordinal为 `0`。 [tensorop_canonical.cu 第 322 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L322)

<a id="args-f86002cab14d1e"></a> `InterleavedTestbed`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_interleaved.h 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L129)

<a id="args-90ad3e5bc8720a"></a> `InterleavedTestbedConv2d`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv2d_testbed_interleaved.h 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L204)

<a id="args-1baa883216dd50"></a> `KernelCoop`：属性结果为 `&props`，device ordinal为 `0`。 [77_blackwell_fmha_bwd.cu 第 936 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L936)

<a id="args-09ea3df662daf4"></a> `MultistageInterleavedTestbed`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [multistage_testbed_interleaved.h 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L131)

<a id="args-8211ba07eef871"></a> `MultistageTestbed`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [multistage_testbed.h 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L126)

<a id="args-66227247a02257"></a> `NVSHMEMNDAlloc`：属性结果为 `&device_prop`，device ordinal为 `device_id`。 [mixed_comm.cu 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mixed_comm.cu#L104)

<a id="args-9c79a97a814439"></a> `Options`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [ada_fp8_blockwise.cu 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/94_ada_fp8_blockwise/ada_fp8_blockwise.cu#L343)

<a id="args-14c351be2ba1a8"></a> `Options`：属性结果为 `&props`，device ordinal为 `0`。 [gemm_softmax.cu 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L177)

<a id="args-798ccca19978d5"></a> `Options`：属性结果为 `&props`，device ordinal为 `current_device_id`。 [55_hopper_int4_fp8_gemm.cu 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L551)

<a id="args-84958858478b40"></a> `Options`：属性结果为 `&props`，device ordinal为 `options.device`。 [113_hopper_gemm_fused_act.cu 第 513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L513)

<a id="args-badbeab015fd16"></a> `Result`：属性结果为 `&prop`，device ordinal为 `dev`。 [gpu_pipe_microbench.cu 第 870 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L870)

<a id="args-b7661df8c1b390"></a> `Result`：属性结果为 `&props`，device ordinal为 `0`。 [30_wgrad_split_k.cu 第 704 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L704)

<a id="args-0099b1861dc74c"></a> `Result`：属性结果为 `&props`，device ordinal为 `current_device_id`。 [70_blackwell_fp8_gemm.cu 第 641 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L641)

<a id="args-b9076f9cafaf32"></a> `Runner`：属性结果为 `&props`，device ordinal为 `0`。 [77_blackwell_mla.cu 第 767 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L767)

<a id="args-7becbc6ee8119f"></a> `Runner`：属性结果为 `&props`，device ordinal为 `current_device_id`。 [62_hopper_sparse_gemm.cu 第 571 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L571)

<a id="args-2cb0621cc6247c"></a> `SparseTestbed`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed.h 第 1350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1350)

<a id="args-f346db4e770408"></a> `Testbed`：属性结果为 `&device_prop`，device ordinal为 `device_id`。 [testbed.h 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/testbed.h#L121)

<a id="args-732a13ead05089"></a> `Testbed`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed.h 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L205)

<a id="args-b86602409fbe3a"></a> `Testbed`：属性结果为 `&props`，device ordinal为 `0`。 [gemm_permute.cu 第 819 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L819)

<a id="args-868ff30677aaf1"></a> `Testbed3xPlanarComplex`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [gemm_testbed_3x_planar_complex.hpp 第 352 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L352)

<a id="args-6ae13db7aea9a1"></a> `TestbedAttention`：属性结果为 `&props`，device ordinal为 `0`。 [fused_multihead_attention_fixed_seqlen.cu 第 1043 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L1043)

<a id="args-b615d6cc1d321e"></a> `TestbedClusterLaunch`：属性结果为 `&device_prop`，device ordinal为 `device_id`。 [testbed_cluster_launch_control.h 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/testbed_cluster_launch_control.h#L121)

<a id="args-39203abfc5126e"></a> `TestbedComplex`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed.h 第 450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L450)

<a id="args-557f445e385518"></a> `TestbedConv2d`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv2d_testbed.h 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L204)

<a id="args-f0f4de40a3819d"></a> `TestbedConv2dWithAbsMax`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv2d_with_absmax_testbed.h 第 442 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_absmax_testbed.h#L442)

[返回cudaGetDeviceProperties 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
