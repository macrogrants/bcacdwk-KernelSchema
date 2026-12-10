# PORTABLE · 读具名调用的输入（18）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-559004f9458edb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [nccl_ep.cc 第 649 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L649)

<a id="read-3f7fbd4bb320f7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [net.cc 第 465 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L465)

<a id="read-7a2d8bc8f849e4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [memory_handler.h 第 148 行等 10 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/memory_handler.h#L148)

<a id="read-8f6555df0f7caa"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [filter_architecture.cpp 第 46 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/common/filter_architecture.cpp#L46)

<a id="read-2598e3a0be4fec"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [naive_ws_hgemm_sm8x.cu 第 440 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L440)

<a id="read-ecaae08e32280e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [nvrtcc_common.h 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/nvrtc/nvrtcc_common.h#L50)

<a id="read-8da4e1022f4956"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [util.h 第 221 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/util.h#L221)

<a id="read-22f67bd44c19ea"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [filter_architecture.cpp 第 47 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/common/filter_architecture.cpp#L47)

<a id="read-77536bb7032538"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [fused_sampler_temperature.cu 第 408 行等 5 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L408)

<a id="read-afeda08ba3b057"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [single_write_test.cu 第 144 行等 2 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L144)

<a id="read-f86e9ab89b21e9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [force_include.h 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/force_include.h#L64)

<a id="read-3c4d4794c9b7f9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [nccl_utils.h 第 35 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/common/include/nccl_utils.h#L35)

<a id="read-c7fdb57b4e69c5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [filter_architecture.cpp 第 46 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/common/filter_architecture.cpp#L46)

<a id="read-80c36db43757b6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [MonteCarlo_kernel.cu 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_kernel.cu#L61)

<a id="read-ff9871db207d12"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [example.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/basic/example.cu#L74)

<a id="read-3944f67f780c59"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [flash_attn_cute.cu 第 17 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L17)

<a id="read-65efb65bc6b80d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [multicast_object_manager.cc 第 30 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/communicator/multicast_object_manager.cc#L30)

<a id="read-930fceca56714b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [main.cu 第 9 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/getsm/main.cu#L9)

<a id="read-11697ebe87d13c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [host_device_comparison.h 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/host_device_comparison.h#L24)

<a id="read-2e911398950d78"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [test_tma.cu 第 109 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_tma.cu#L109)

<a id="read-58212f4926b446"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [inspector.cc 第 36 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/inspector.cc#L36)

<a id="read-8c48d5d2676d27"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [main.cc 第 49 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/01_communicators/02_one_device_per_pthread/main.cc#L49)

<a id="read-b8456968f3bbe8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [helpers.h 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L71)

<a id="read-8f58c9ab17dfbb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [checks.h 第 18 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/checks.h#L18)

<a id="read-f161b11941eb3e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [vectorAdd_cudastf.cu 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/0_Introduction/vectorAdd/vectorAdd_cudastf.cu#L118)

<a id="read-e63576ddac41d5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [util.h 第 221 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/util.h#L221)

<a id="read-e852b677ce9e98"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `launchErr`。 [trtllm_moe_alltoall.cu 第 116 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_moe_alltoall.cu#L116)

<a id="read-2ae14c8b6d42af"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_ptr_array_planar_complex.hpp 第 500 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L500)

<a id="read-f3fbef8f6bb348"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [helper.h 第 57 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/common/helper.h#L57)

<a id="read-3d55d43e0ec6b5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [tu_b.cu 第 14 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_b.cu#L14)

<a id="read-7c679defb47dba"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [testframework.cu 第 118 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/cuda/testframework.cu#L118)

<a id="read-9287bc46bb51ed"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x.hpp 第 480 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L480)

<a id="read-bd18ab99a3f1d5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_evt.hpp 第 1403 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1403)

<a id="read-b416c61e197dcd"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cooperative_gemm_common.hpp 第 467 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L467)

<a id="read-5620ebcd538abd"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [tu_b.cu 第 16 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_b.cu#L16)

<a id="read-185c685615f84e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [tu_a.cu 第 16 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_a.cu#L16)

<a id="read-df6bcc138c02ae"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cluster_launch.cu 第 240 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L240)

<a id="read-649b9a2ac8bfc8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_evt.hpp 第 1411 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1411)

<a id="read-bc6f3d551cae43"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [multistage_testbed.h 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed.h#L194)

<a id="read-6e378f25831096"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_ptr_array.hpp 第 2099 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2099)

<a id="read-a63ccc4ab164ca"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cooperative_gemm_common.hpp 第 467 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L467)

<a id="read-83cd37010758a1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_ptr_array.hpp 第 2025 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2025)

<a id="read-a4f2b2f642ad35"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x.hpp 第 480 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L480)

<a id="read-3fe43b9aecc4f2"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [multistage_testbed.h 第 194 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/multistage_testbed.h#L194)

<a id="read-7be3b34aed1344"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_tensor_broadcast.hpp 第 400 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L400)

<a id="read-ed8ccf045d2a41"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cluster_launch.cu 第 240 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L240)

<a id="read-2abffb4783e5e1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x.hpp 第 480 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L480)

<a id="read-be8735ee24fe72"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_ptr_array.hpp 第 2101 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2101)

<a id="read-dd903072c3d08e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [multistage_testbed.h 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed.h#L194)

<a id="read-b12bb19e22ecda"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [helper.h 第 57 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/common/helper.h#L57)

<a id="read-9e7f21f89131cd"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cooperative_copy.cu 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L218)

<a id="read-6af54f3b4b9bc4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cooperative_copy.cu 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L218)

<a id="read-a8a81514cb0d8f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cudaUtils.h 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaUtils.h#L144)

<a id="read-3ad9b2bc297704"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [tu_a.cu 第 14 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_a.cu#L14)

<a id="read-5948c68d149f5f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_ptr_array.hpp 第 2101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2101)

<a id="read-61cd9b3a3beaab"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_tensor_broadcast.hpp 第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L400)

<a id="read-ba6ad402624fd3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_planar_complex.hpp 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L446)

<a id="read-a286fab1be0ed9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [cooperative_gemm_common.hpp 第 462 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L462)

<a id="read-e1ee463b8bfc65"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x.hpp 第 486 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L486)

<a id="read-b9251521b379c0"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_testbed_3x_evt.hpp 第 1403 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1403)

<a id="read-97db265a7fe53a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `code`。 [cudaUtils.h 第 76 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L76)

<a id="read-e6227fcfa78a20"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e.cudaError()`。 [mixed_dtype_utils.hpp 第 54 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L54)

<a id="read-1f8e50ea409aad"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e.cudaError()`。 [mixed_dtype_utils.hpp 第 52 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L52)

<a id="read-57d29618b4168a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e.cudaError()`。 [mixed_dtype_utils.hpp 第 52 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L52)

<a id="read-ee50db9d36689f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e.cudaError()`。 [mixed_dtype_utils.hpp 第 53 行等 3 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L53)

<a id="read-fd932baae05b77"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `e.cudaError()`。 [mixed_dtype_utils.hpp 第 53 行等 3 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L53)

<a id="read-2d55d9ba2b501b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv3d_testbed.h 第 264 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_testbed.h#L264)

<a id="read-68c3c4b203f3b6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_testbed.h 第 266 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_testbed.h#L266)

<a id="read-1f791150988c84"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_softmax.cu 第 180 行等 8 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/35_gemm_softmax/gemm_softmax.cu#L180)

<a id="read-899671be4027f6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_layernorm.cu 第 215 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L215)

<a id="read-6f7401729d2414"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [filter_format_transformer.cu 第 164 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L164)

<a id="read-eca358675ce14a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_testbed.h 第 266 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L266)

<a id="read-69fd7c3257bdf3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_testbed.h 第 266 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed.h#L266)

<a id="read-f3e973a05abb9f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [depthwise_conv2d_direct_conv_testbed.h 第 215 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L215)

<a id="read-a556535b56caf5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_with_broadcast_testbed.h 第 329 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_with_broadcast_testbed.h#L329)

<a id="read-9442838ee50f3f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_with_reduction_testbed.h 第 258 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_with_reduction_testbed.h#L258)

<a id="read-dbadd5783669f2"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_softmax.cu 第 180 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L180)

<a id="read-9ad9b175efacca"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv3d_testbed.h 第 264 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_testbed.h#L264)

<a id="read-d567f0f116337f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_conv.hpp 第 462 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L462)

<a id="read-bae55c169bb931"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_layernorm.cu 第 215 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L215)

<a id="read-1c11002cd1e771"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_conv.hpp 第 462 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L462)

<a id="read-5a982f5be412b3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_with_reduction_testbed.h 第 258 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_with_reduction_testbed.h#L258)

<a id="read-2d9760e49c2624"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv3d_testbed.h 第 264 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_testbed.h#L264)

<a id="read-db3e9c500e43ba"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_with_reduction_testbed.h 第 258 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_reduction_testbed.h#L258)

<a id="read-1f9dbe7fc5fd51"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_softmax.cu 第 180 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_softmax.cu#L180)

<a id="read-3f244203d5417f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [filter_format_transformer.cu 第 164 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L164)

<a id="read-2751a15279064c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [depthwise_conv2d_direct_conv_testbed.h 第 215 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L215)

<a id="read-91f2612948f252"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv3d_with_broadcast_testbed.h 第 343 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L343)

<a id="read-b162e973242590"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_conv.hpp 第 435 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L435)

<a id="read-39df40c79afa8b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv3d_with_broadcast_testbed.h 第 343 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L343)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
