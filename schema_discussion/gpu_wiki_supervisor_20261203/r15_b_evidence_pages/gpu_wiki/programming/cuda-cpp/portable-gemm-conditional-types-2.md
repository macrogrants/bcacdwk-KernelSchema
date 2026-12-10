# PORTABLE gemm · 复合类型与条件选择（2）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-572237cd27096ba"></a> `AccumLambdaIteratorSimt`。此特化执行编译期谓词 `cutlass::platform:: is_same<typename T::Layout, cutlass::layout::RowMajor>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L239)

<a id="pred-8d9067966852091"></a> `AccumLambdaIteratorSm70`。此特化执行编译期谓词 `cutlass::platform:: is_same<typename T::Layout, cutlass::layout::RowMajor>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L121)

<a id="pred-59b0525146451fa"></a> `AccumLambdaIteratorSm70`。此特化执行编译期谓词 `cutlass::platform:: is_same<typename T::Layout, cutlass::layout::RowMajor>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L121)

<a id="pred-03003189bd904ef"></a> `AccumLambdaIteratorSm80`。此特化执行编译期谓词 `cutlass::platform:: is_same<typename T::Layout, cutlass::layout::RowMajor>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 48 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L48)

<a id="pred-1e06c5dc939c12d"></a> `AccumLambdaIteratorSm80`。此特化执行编译期谓词 `cutlass::platform:: is_same<typename T::Layout, cutlass::layout::RowMajor>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 48 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L48)

<a id="pred-a4e302e10dab22c"></a> `BaseSchedule`。排除以下情形（`RemoteD` 必须为真）。 [原特化第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L135)

<a id="pred-6865ad60d7df851"></a> `BaseSchedule`。排除以下情形（`RemoteD` 必须为真）。 [原特化第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L135)

<a id="pred-d0955cb50fab1d7"></a> `BaseSchedule`。排除以下情形（`RemoteD` 必须为真）。 [原特化第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_base_schedule.hpp#L135)

<a id="pred-42624ae83e64946"></a> `ClusterLauncher::checked_addressof`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)，前项的 else 分支 生效时，（排除以下情形（编译期类型判定 `is_rvalue_reference` 必须对 `Arg` 成立））或（排除以下情形（编译期类型判定 `is_const` 必须对 `Arg` 成立））。 [原特化第 309 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/cluster_launch.hpp#L309)

<a id="pred-baaf1b11f2936cf"></a> `ClusterLauncher::checked_addressof`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)，前项的 else 分支 生效时，（排除以下情形（编译期类型判定 `is_rvalue_reference` 必须对 `Arg` 成立））或（排除以下情形（编译期类型判定 `is_const` 必须对 `Arg` 成立））。 [原特化第 308 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/cluster_launch.hpp#L308)

<a id="pred-0b41dafefb08ed4"></a> `ClusterLauncher::checked_addressof`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)，前项的 else 分支 生效时，（排除以下情形（编译期类型判定 `is_rvalue_reference` 必须对 `Arg` 成立））或（排除以下情形（编译期类型判定 `is_const` 必须对 `Arg` 成立））。 [原特化第 166 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/cluster_launch.hpp#L166)

<a id="pred-7d0b870a90934f3"></a> `ConstSubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 79 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L79)

<a id="pred-6039201d2d7070c"></a> `ConstSubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L116)

<a id="pred-8978d6bb40810b8"></a> `DefaultGemm`。旧版生成头的源码视图 生效时，`kEpilogueElementsPerAccess` 必须等于 `1`。 [原特化第 l00426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00426)

<a id="pred-a3549aba952ec9e"></a> `DefaultGemm`。旧版生成头的源码视图 生效时，`kEpilogueElementsPerAccess` 必须等于 `1`。 [原特化第 l00505 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemm_8h_source.html#l00505)

<a id="pred-091eff2d9370027"></a> `DistributedGemmUniversalAdapter::initialize`。条件分支 (iteration > 0 && HasMemcpy) 生效时，（排除以下情形（`DistSchedule::HasMemcpy` 必须为真））或（（`DistSchedule::MemcpyA` 必须为真）或（`DistSchedule::MemcpyB` 必须为真））。 [原特化第 388 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L388)

<a id="pred-5df011c5132b54d"></a> `DistributedGemmUniversalAdapter::initialize`。条件分支 (iteration > 0 && HasMemcpy) 生效时，（排除以下情形（`DistSchedule::HasMemcpy` 必须为真））或（（`DistSchedule::MemcpyA` 必须为真）或（`DistSchedule::MemcpyB` 必须为真））。 [原特化第 431 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L431)

<a id="pred-db9a6fbf67ececc"></a> `DistributedGemmUniversalAdapter::initialize`。条件分支 (iteration > 0 && HasMemcpy) 生效时，（排除以下情形（`DistSchedule::HasMemcpy` 必须为真））或（（`DistSchedule::MemcpyA` 必须为真）或（`DistSchedule::MemcpyB` 必须为真））。 [原特化第 431 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L431)

<a id="pred-f455eff8455db1c"></a> `DistributedGemmUniversalAdapter::initialize`。条件分支 (iteration > 0 && HasMemcpy) 生效时，（排除以下情形（`DistSchedule::HasMemcpy` 必须为真））或（（`DistSchedule::MemcpyA` 必须为真）或（`DistSchedule::MemcpyB` 必须为真））。 [原特化第 388 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L388)

<a id="pred-e84d4e87a7ea0ad"></a> `DistributedGemmUniversalAdapter::initialize`。条件分支 (iteration > 0 && HasMemcpy) 生效时，（排除以下情形（`DistSchedule::HasMemcpy` 必须为真））或（（`DistSchedule::MemcpyA` 必须为真）或（`DistSchedule::MemcpyB` 必须为真））。 [原特化第 431 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L431)

<a id="pred-6dd607070d29886"></a> `ForwardCoordIterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 533 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L533)

<a id="pred-83191216b29d8cd"></a> `ForwardCoordIterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 915 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L915)

<a id="pred-b927f27f19d4ca7"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00178)

<a id="pred-fc70d807f0313dc"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00193)

<a id="pred-bd746bab469ba4a"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00217)

<a id="pred-2d6cb57e4130636"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00233)

<a id="pred-38e3ae18173954a"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00258)

<a id="pred-70380d7c78337b6"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00273)

<a id="pred-a04d13ee62f7b55"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00193)

<a id="pred-f9ad17bb4340e74"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00208)

<a id="pred-c9d77255982785a"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00232)

<a id="pred-ac805868b894cd2"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00248)

<a id="pred-f3f4b0bbe656338"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00273)

<a id="pred-4d63d0900c8ce78"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00288)

<a id="pred-d9ac64f10fe3f93"></a> `Gemm`。旧版生成头的源码视图 生效时，同时满足：（`TensorRefCollectionA::kRank` 必须等于 `2`）；（`TensorRefCollectionB::kRank` 必须等于 `2`）；（`TensorRefCollectionC::kRank` 必须等于 `2`）。 [原特化第 l00313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00313)

<a id="pred-e3c4f5cfd3bcb2b"></a> `GemmUniversal3xOperation::update_arguments_`。排除以下情形（（`is_StrideA_Layout` 必须为真）且（`is_StrideB_Layout` 必须为真））。 [原特化第 427 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L427)

<a id="pred-cc4c9a3de415c9d"></a> `GemmUniversal3xOperation::update_arguments_`。排除以下情形（（`is_StrideA_Layout` 必须为真）且（`is_StrideB_Layout` 必须为真））。 [原特化第 415 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L415)

<a id="pred-2fb82ffab9c0486"></a> `GemmUniversal3xOperation::update_arguments_`。排除以下情形（（`is_StrideA_Layout` 必须为真）且（`is_StrideB_Layout` 必须为真））。 [原特化第 430 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L430)

<a id="pred-5a682c09beeafbb"></a> `GemmUniversal3xOperation::update_arguments_`。排除以下情形（（`is_StrideA_Layout` 必须为真）且（`is_StrideB_Layout` 必须为真））。 [原特化第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L415)

<a id="pred-44b62a2898a0dae"></a> `HostCollectiveEpilogue`。排除以下情形（（`IsColBiasEnabled` 必须为真）且（`IsRowBiasEnabled` 必须为真））。 [原特化第 1920 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1920)

<a id="pred-2a0d9f55c115fd1"></a> `HostCollectiveEpilogue`。排除以下情形（（`IsColBiasEnabled` 必须为真）且（`IsRowBiasEnabled` 必须为真））。 [原特化第 1920 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1920)

<a id="pred-dbf4ef29cbbd38a"></a> `HostCollectiveEpilogue`。排除以下情形（（`IsColBiasEnabled` 必须为真）且（`IsRowBiasEnabled` 必须为真））。 [原特化第 1920 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1920)

<a id="pred-0b9c575eeb305fc"></a> `HostCollectiveEpilogue`。排除以下情形（（`IsColBiasEnabled` 必须为真）且（`IsRowBiasEnabled` 必须为真））。 [原特化第 1415 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1415)

<a id="pred-76ea0d295c101ad"></a> `ImplicitGemmConvolutionStridedDgrad`。（（（`ThreadblockSwizzle`、`threadblock::StridedDgradHorizontalThreadblockSwizzle` 必须满足“类型相同”）或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<1>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<4>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<8>` 必须满足“类型相同”）。 [原特化第 133 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L133)

<a id="pred-49773842dccf1d8"></a> `ImplicitGemmConvolutionStridedDgrad`。（（（`ThreadblockSwizzle`、`threadblock::StridedDgradHorizontalThreadblockSwizzle` 必须满足“类型相同”）或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<1>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<4>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<8>` 必须满足“类型相同”）。 [原特化第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L133)

<a id="pred-4dcdfd74c7ee7e1"></a> `ImplicitGemmConvolutionStridedDgrad`。（（（`ThreadblockSwizzle`、`threadblock::StridedDgradHorizontalThreadblockSwizzle` 必须满足“类型相同”）或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<1>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<4>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<8>` 必须满足“类型相同”）。 [原特化第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L133)

<a id="pred-448a5b6aabe5a98"></a> `ImplicitGemmConvolutionStridedDgrad`。（（（`ThreadblockSwizzle`、`threadblock::StridedDgradHorizontalThreadblockSwizzle` 必须满足“类型相同”）或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<1>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<4>` 必须满足“类型相同”））或（`ThreadblockSwizzle`、`threadblock::StridedDgradIdentityThreadblockSwizzle<8>` 必须满足“类型相同”）。 [原特化第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L133)

<a id="pred-f9ba18137a1b31b"></a> `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_A`。条件分支 (has_dereference<FrgTypeA>::value) 生效时，（（`ValTypeA`、`typename remove_cvref_t<ATensor>::value_type` 必须满足“类型相同”）或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `8`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `8`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `6`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `4`））））或（（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 取值等于 `4`）且（（（`sizeof_bits_v<ValTypeA>` 取值等于 `4`）或（`sizeof_bits_v<ValTypeA>` 取值等于 `3`））或（`sizeof_bits_v<ValTypeA>` 取值等于 `2`）））。 [原特化第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L156)

<a id="pred-9e764d460e3aa44"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-29b54a164fa462c"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-b2a5254fac6b7ec"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-89187857615fd4c"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-fadd93c464c8137"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-f285490e49d3863"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-ed6bbeadc555579"></a> `MainloopSm90ArrayTmaGmmaWarpSpecializedBlockwise`。编译期类型判定 `is_any_of` 必须对 `KernelSchedule, KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise, KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise` 成立。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L423)

<a id="pred-e4a9d3cb0ec3ee5"></a> `MainloopSm90TmaGmmaRmemAWarpSpecializedMixedInput`。（（（（（`Schedule`、`KernelTmaWarpSpecialized` 必须满足“类型相同”）或（`Schedule`、`KernelTmaWarpSpecializedMixedInput` 必须满足“类型相同”））或（`Schedule`、`KernelTmaWarpSpecializedPingpong` 必须满足“类型相同”））或（`Schedule`、`KernelTmaWarpSpecializedPingpongMixedInput` 必须满足“类型相同”））或（`Schedule`、`KernelTmaWarpSpecializedCooperative` 必须满足“类型相同”））或（`Schedule`、`KernelTmaWarpSpecializedCooperativeMixedInput` 必须满足“类型相同”）。 [原特化第 204 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L204)

<a id="pred-24b1f0c8a99f833"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。排除以下情形（（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Cooperative` 必须满足“类型相同”）或（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Pingpong` 必须满足“类型相同”））。 [原特化第 81 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L81)

<a id="pred-da60bc5080cee35"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。排除以下情形（（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Cooperative` 必须满足“类型相同”）或（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Pingpong` 必须满足“类型相同”））。 [原特化第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L81)

<a id="pred-f9012710d1d467c"></a> `MakeTensor::operator()`。条件分支 (has_dereference<Arg0>::value)，前项的 else 分支 生效时，参数包中的元素按折叠运算逐项检查 `(is_static<Arg0>::value && ... && is_static<Args>::value)`。 [原特化第 370 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L370)

<a id="pred-742f3304f738abc"></a> `MakeTensor::operator()`。条件分支 (has_dereference<Arg0>::value)，前项的 else 分支 生效时，参数包中的元素按折叠运算逐项检查 `(is_static<Arg0>::value && ... && is_static<Args>::value)`。 [原特化第 370 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L370)

<a id="pred-c0d42350e2cf743"></a> `MmaTensorOpComputeBWithF16`。（（（`typename ArchMmaOperator::ElementA`、`half_t` 必须满足“类型相同”）且（`typename ArchMmaOperator::ElementB`、`half_t` 必须满足“类型相同”））或（（（`typename ArchMmaOperator::ElementA`、`bfloat16_t` 必须满足“类型相同”）且（`typename ArchMmaOperator::ElementB`、`bfloat16_t` 必须满足“类型相同”））且（`ArchTag::kMinComputeCapability` 取值至少为 `80`）））或（（（`typename ArchMmaOperator::ElementA`、`float_e4m3_t` 必须满足“类型相同”）且（`typename ArchMmaOperator::ElementB`、`float_e4m3_t` 必须满足“类型相同”））且（`ArchTag::kMinComputeCapability` 取值至少为 `89`））。 [原特化第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L109)

<a id="pred-24765331562601f"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6232 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6232)

<a id="pred-7001d6aa780798b"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6348 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6348)

<a id="pred-4123801b2d6d59d"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 3348 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3348)

<a id="pred-079ea9e71d062cc"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6488 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6488)

<a id="pred-6fa8a3f51102806"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6604 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6604)

<a id="pred-6b7574aff540ecf"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6366 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6366)

<a id="pred-951990e4a8c123d"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6482 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6482)

<a id="pred-35c803b8141c8a3"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6612 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6612)

<a id="pred-6aeb5540a91a4a1"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6728 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6728)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
