# cudaGetDeviceProperties · 调用时的参数与作用域（2）

查询指定 device 实例的属性；离线编译 target 与这次查询的对象分开核。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9bed6b246c4b67"></a> `TestbedConv2dWithBroadcast`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv2d_with_broadcast_testbed.h 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_broadcast_testbed.h#L267)

<a id="args-8274ec45576758"></a> `TestbedConv2dWithReduction`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv2d_with_reduction_testbed.h 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_reduction_testbed.h#L195)

<a id="args-d7da1c12a5f39e"></a> `TestbedConv3d`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv3d_testbed.h 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_testbed.h#L197)

<a id="args-daad39b761316c"></a> `TestbedConv3dWithBroadcast`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [conv3d_with_broadcast_testbed.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L280)

<a id="args-b2305e63573abe"></a> `TestbedDepthwiseDirectConv2d`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [depthwise_conv2d_direct_conv_testbed.h 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_direct_conv_testbed.h#L162)

<a id="args-884c6eb0c55c04"></a> `TestbedGemmWithBroadcast`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_gemm_with_broadcast.h 第 401 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L401)

<a id="args-9aca06894d9c6a"></a> `TestbedGemmWithReduction`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_gemm_with_reduction.h 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L375)

<a id="args-b0e206cc46336d"></a> `TestbedGrouped`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [ada_fp8_gemm_grouped.cu 第 1100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L1100)

<a id="args-ee532e8c82b4d9"></a> `TestbedGrouped`：属性结果为 `&props`，device ordinal为 `0`。 [gemm_grouped.cu 第 1438 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L1438)

<a id="args-81207091e74607"></a> `TestbedImpl`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [gemm_testbed_3x.hpp 第 2824 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2824)

<a id="args-115ccc6b692df0"></a> `TestbedPlanarComplex`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_planar_complex.h 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_planar_complex.h#L137)

<a id="args-3480d8217d6ac6"></a> `TestbedPlanarComplex`：属性结果为 `&props`，device ordinal为 `0`。 [planar_complex.cu 第 499 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L499)

<a id="args-671e457bcb1f7d"></a> `TestbedRank2KUniversal`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_rank_k_universal.h 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L285)

<a id="args-e74182af62854a"></a> `TestbedRunner`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [ada_fp8_gemm.cu 第 565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L565)

<a id="args-b4a3fe591d8fd5"></a> `TestbedRunner`：属性结果为 `&props`，device ordinal为 `0`。 [ada_fp8_gemm.cu 第 765 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/58_ada_fp8_gemm/ada_fp8_gemm.cu#L765)

<a id="args-e15fffb90e5460"></a> `TestbedSplitK`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_splitk.h 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_splitk.h#L85)

<a id="args-3b4dc843f00ce2"></a> `TestbedSymmUniversal`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_symm_universal.h 第 324 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_symm_universal.h#L324)

<a id="args-30805d691a8b03"></a> `TestbedTrmmUniversal`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_trmm_universal.h 第 361 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_trmm_universal.h#L361)

<a id="args-287acdec08cab3"></a> `TestbedUniversal`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed_universal.h 第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_universal.h#L296)

<a id="args-65efe27fb08fc3"></a> `TransformTestbed`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed.h 第 759 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L759)

<a id="args-683b53a858bc74"></a> `TransformedTestbedComplex`：属性结果为 `&properties`，device ordinal为 `device_idx`。 [testbed.h 第 995 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L995)

<a id="args-3c5cfad5820dfb"></a> `checked_host_memory_resource`：属性结果为 `&prop`，device ordinal为 `device`。 [checked_allocator.cuh 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/checked_allocator.cuh#L189)

<a id="args-43b7bdfbc716f6"></a> `fi_info`：属性结果为 `&prop`，device ordinal为 `gpu_id`。 [libfabric_topology_test.cpp 第 323 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/utils/libfabric/libfabric_topology_test.cpp#L323)

<a id="args-d526e7df4c8f5a"></a> `ifndef FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_ & if defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`：属性结果为 `&props`，device ordinal为 `device_id`。 [gemm_groupwise_sm120.cuh 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L142)

<a id="args-65c441bb12d041"></a> `ifndef FLASHINFER_UTILS_CUH_`：属性结果为 `&device_prop`，device ordinal为 `device_id`。 [utils.cuh 第 371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L371)

<a id="args-058b0c25ebf544"></a> `ifndef _LIBCUDACXX_FORCE_INCLUDE_H`：属性结果为 `&device_prop`，device ordinal为 `dev`。 [force_include.h 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/force_include.h#L32)

<a id="args-9c24e4cb535562"></a> `ifndef __COMMON_HOST_DEVICE_H__`：属性结果为 `&props`，device ordinal为 `0`。 [host_device.cuh 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/common/host_device.cuh#L41)

<a id="args-d49b43e65dd21a"></a> `large_key_pair`：属性结果为 `&deviceProp`，device ordinal为 `0`。 [test_merge_sort.cpp 第 681 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_merge_sort.cpp#L681)

<a id="args-16a537c9f1d5a1"></a> `metadata`：属性结果为 `&prop`，device ordinal为 `dev`。 [pooled_allocator.cuh 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/pooled_allocator.cuh#L77)

<a id="args-046d9b2458d339"></a> `ncclEpGroup`：属性结果为 `&device_prop`，device ordinal为 `ep_group->cuda_device_id`。 [nccl_ep.cc 第 1029 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1029)

<a id="args-fb0fb076f46631"></a> `ncclNvmlCCStatus`：属性结果为 `&prop`，device ordinal为 `comm->cudaDev`。 [init.cc 第 695 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L695)

<a id="args-cd391be6faed0b"></a> `ncclXmlNode`：属性结果为 `&devProp`，device ordinal为 `dev`。 [xml.cc 第 767 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.cc#L767)

[返回cudaGetDeviceProperties 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
