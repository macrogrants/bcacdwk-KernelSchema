# PORTABLE gemm · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-4e2b39df2b75841"></a> `dist_gemm_kernel_wrapper`。排除以下情形（`typename BaseKernel::ElementC`、`void` 必须满足“类型相同”）。 [原特化第 86 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L86)

<a id="pred-466535a8e746d03"></a> `dist_gemm_kernel_wrapper`。排除以下情形（`typename BaseKernel::ElementC`、`void` 必须满足“类型相同”）。 [原特化第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L86)

<a id="pred-a01b1872c4b9aa5"></a> `dist_gemm_kernel_wrapper`。排除以下情形（`typename BaseKernel::ElementC`、`void` 必须满足“类型相同”）。 [原特化第 86 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L86)

<a id="pred-e1f9c6efea591de"></a> `dist_gemm_kernel_wrapper`。排除以下情形（`typename BaseKernel::ElementC`、`void` 必须满足“类型相同”）。 [原特化第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/kernel/dist_gemm_kernel_wrapper.hpp#L86)

<a id="pred-0e7d198d9755cb5"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 1018 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L1018)

<a id="pred-7170325ba9b060e"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 645 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L645)

<a id="pred-ca95e92d26caba9"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 1059 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L1059)

<a id="pred-933007d2b5d1a32"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 686 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L686)

<a id="pred-190b87c43b0e11c"></a> `tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00078 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2device_2gemm_8h_source.html#l00078)

<a id="pred-3e0a4c55b57b126"></a> `tools_2util_2include_2cutlass_2util_2reference_2host_2gemm__complex_8h_source`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00077 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm__complex_8h_source.html#l00077)

<a id="pred-800b57c2398bf42"></a> `tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source`。旧版生成头的源码视图 生效时，同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [原特化第 l00071 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2reference_2host_2gemm_8h_source.html#l00071)

<a id="pred-bffcad164a76866"></a> `moe_gemm_tma_ws_launcher`。条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>) 生效时，`EpilogueTag`、`\ tensorrt_llm::cutlass_extensions::EpilogueOpDefault` 必须满足“类型相同”。 [原特化第 352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L352)

<a id="pred-fa1685f62dbf8e4"></a> `moe_gemm_tma_ws_launcher`。条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>) 生效时，（`FUSION` 取值等于 `EpilogueFusion::NONE`）或（`FUSION` 取值等于 `EpilogueFusion::FINALIZE`）。 [原特化第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L262)

<a id="pred-16f092b3c5ca51c"></a> `moe_gemm_tma_ws_launcher`。条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>) 生效时，（`T`、`WeightType` 必须满足“类型相同”）或（`IsWFP4AFP8` 必须为真）。 [原特化第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L256)

<a id="pred-4855a67bef9dd6d"></a> `moe_gemm_tma_ws_launcher`。条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>) 生效时，（（（（`T`、`SafeBF16` 必须满足“类型相同”）或（`T`、`half` 必须满足“类型相同”））或（`T`、`float` 必须满足“类型相同”））或（`IsFP8` 必须为真））或（`IsFP4` 必须为真）。 [原特化第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L268)

<a id="pred-a269892dc97b7b6"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(c * Int<0>{})`。 [原特化第 46 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L46)

<a id="pred-93526975c545233"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(c * Int<0>{})`。 [原特化第 57 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L57)

<a id="pred-6687e9e8f2151ed"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `2*c_value, decltype(c * Int<2>{})`。 [原特化第 47 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L47)

<a id="pred-8f82cef8906fb5a"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `2*c_value, decltype(c * Int<2>{})`。 [原特化第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L58)

<a id="pred-0f60e31b684ecbd"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `c_value, c_type`。 [原特化第 45 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L45)

<a id="pred-471dcd59151786a"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `c_value, c_type`。 [原特化第 56 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L56)

<a id="pred-0df630c19b8e3f5"></a> `SM90_ClusterLaunch / Kernel_3`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED) 生效时，排除以下情形（`decltype(&p1)`、`OverloadedOperatorAmpersand*` 必须满足“类型相同”）。 [原特化第 342 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L342)

<a id="pred-3dbd860fefe67ee"></a> `::TestRuntimeDataTypeSmall`。条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>) 生效时，（（（`InternalElementA`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementA`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（（`InternalElementB`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementB`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））。 [原特化第 3328 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3328)

<a id="pred-ae011a3451c418f"></a> `::TestRuntimeDataTypeSmall`。条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>) 生效时，（（（`InternalElementA`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementA`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（（`InternalElementB`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementB`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））。 [原特化第 3328 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3328)

<a id="pred-dbb16903507170d"></a> `::TestRuntimeDataTypeSmall`。条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>) 生效时，（（（`InternalElementA`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementA`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（（`InternalElementB`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementB`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））。 [原特化第 3326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3326)

<a id="pred-b1816b64c30d8d4"></a> `::TestRuntimeDataTypeSmall`。条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>) 生效时，（（（`InternalElementA`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementA`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（（`InternalElementB`、`cutlass::type_erased_dynamic_float8_t` 必须满足“类型相同”）或（`InternalElementB`、`cutlass::type_erased_dynamic_float6_t` 必须满足“类型相同”））或（`InternalElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））。 [原特化第 2815 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2815)

<a id="pred-5e25f55812ad3a0"></a> `::bit_width`。要求无符号整数；实际模板参数 `T`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/math.hpp#L148)

<a id="pred-e72e3b9b4846853"></a> `::bit_width`。要求无符号整数；实际模板参数 `T`。 [原特化第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/math.hpp#L147)

<a id="pred-3b6fc435c521359"></a> `::bit_width`。要求无符号整数；实际模板参数 `T`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/math.hpp#L148)

<a id="pred-c7c2e248bbfc2d4"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1051 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1051)

<a id="pred-2190d953e306104"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1061 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1061)

<a id="pred-e8e47bc8258e9d7"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1156)

<a id="pred-8774e62e4b6e761"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1166 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1166)

<a id="pred-e3a607c5f85fdfb"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1203)

<a id="pred-1c799b7681799d9"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1213)

<a id="pred-dd44aa3317575d4"></a> `::conj_tester`。条件分支 (is_cuComplex) 生效时，（排除以下情形（编译期类型判定 `is_arithmetic` 必须对 `T` 成立））且（（编译期类型判定 `has_unqualified_conj` 必须对 `T` 成立）或（编译期类型判定 `has_cutlass_conj` 必须对 `T` 成立））。 [原特化第 384 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L384)

<a id="pred-889a4da558b497e"></a> `::conj_tester`。条件分支 (is_cuComplex) 生效时，（排除以下情形（编译期类型判定 `is_arithmetic` 必须对 `T` 成立））且（（编译期类型判定 `has_unqualified_conj` 必须对 `T` 成立）或（编译期类型判定 `has_cutlass_conj` 必须对 `T` 成立））。 [原特化第 385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L385)

<a id="pred-e59134ebb51cc78"></a> `::cooperative_copy`。条件分支 (total_elem % NumThreads != 0)，前项的 else 分支 生效时，（维度可以按该方向对应；判定实参 `common_domain_src, common_domain_dst`）或（维度可以按该方向对应；判定实参 `common_domain_dst, common_domain_src`）。 [原特化第 251 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L251)

<a id="pred-a15922f5767d5a1"></a> `::cooperative_copy`。条件分支 (total_elem % NumThreads != 0)，前项的 else 分支 生效时，（维度可以按该方向对应；判定实参 `common_domain_src, common_domain_dst`）或（维度可以按该方向对应；判定实参 `common_domain_dst, common_domain_src`）。 [原特化第 252 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L252)

<a id="pred-e5967f5cb2a4e77"></a> `::cooperative_gemm`。维度可以按该方向对应；判定实参 `shape(ref_c_frag{}), shape(tCrC)`。 [原特化第 463 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/cooperative_gemm.hpp#L463)

<a id="pred-c9ff65e8d2f59c0"></a> `::cooperative_gemm`。维度可以按该方向对应；判定实参 `shape(ref_c_frag{}), shape(tCrC)`。 [原特化第 463 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L463)

<a id="pred-ba0a931a6957aca"></a> `::cooperative_gemm`。维度可以按该方向对应；判定实参 `shape(ref_c_frag{}), shape(tCrC)`。 [原特化第 443 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L443)

<a id="pred-9671a29b4544341"></a> `::cooperative_gemm`。维度可以按该方向对应；判定实参 `shape(ref_c_frag{}), shape(tCrC)`。 [原特化第 463 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L463)

<a id="pred-6576303568a4783"></a> `::dispatchMoeGemmFinalDispatchTmaWarpSpecialized`。（（`Arch::kMinComputeCapability` 取值等于 `90`）且（编译期类型判定 `isValidHopperMOESpecialisation` 必须对 `T, WeightType, EpilogueTag` 成立））或（（`Arch::kMinComputeCapability` 取值至少为 `100`）且（编译期类型判定 `isValidBlackwellMOESpecialisation` 必须对 `T, WeightType, EpilogueTag` 成立））。 [原特化第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L120)

<a id="pred-3bb62f9aca4cacc"></a> `::enum_to_shape_tuple`。（编译期类型判定 `is_enum` 必须对 `TEnum` 成立）且（`std::underlying_type_t<TEnum>`、`int` 必须满足“类型相同”）。 [原特化第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm_configs.h#L92)

<a id="pred-71f0bfe9b9fc60e"></a> `::forward`。排除以下情形（编译期类型判定 `is_lvalue_reference` 必须对 `T` 成立）。 [原特化第 143 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/type_traits.hpp#L143)

<a id="pred-614d5dbbdacf7dd"></a> `::forward`。排除以下情形（编译期类型判定 `is_lvalue_reference` 必须对 `T` 成立）。 [原特化第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/type_traits.hpp#L190)

<a id="pred-6bf4f53106a2dfe"></a> `::forward`。排除以下情形（编译期类型判定 `is_lvalue_reference` 必须对 `T` 成立）。 [原特化第 165 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/util/type_traits.hpp#L165)

<a id="pred-5944582ac279d6a"></a> `::get_tile_shape_name`。（编译期类型判定 `is_enum` 必须对 `TEnum` 成立）且（`std::underlying_type_t<TEnum>`、`int` 必须满足“类型相同”）。 [原特化第 239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm_configs.h#L239)

<a id="pred-5b205cb8c038313"></a> `::log_2`。要求无符号整数；实际模板参数 `T`。 [原特化第 323 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/math.hpp#L323)

<a id="pred-01dc89f47f52ac5"></a> `::log_2`。要求无符号整数；实际模板参数 `T`。 [原特化第 322 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/math.hpp#L322)

<a id="pred-5ae72d082ac5ed2"></a> `::log_2`。要求无符号整数；实际模板参数 `T`。 [原特化第 323 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/math.hpp#L323)

<a id="pred-ad215673e8e62db"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 560 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L560)

<a id="pred-4f797f015a116fe"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 575 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L575)

<a id="pred-be1f8e1ccccf89e"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Coord`。 [原特化第 561 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L561)

<a id="pred-35ce2422188fec9"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Shape`。 [原特化第 562 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L562)

<a id="pred-13f27406f4b27c8"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 400 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L400)

<a id="pred-de65e7840b1e0c0"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 412 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L412)

<a id="pred-c9f9b69c48edb7a"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 398 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L398)

<a id="pred-0597721dd810a58"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 410 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L410)

<a id="pred-04c12122ae5846d"></a> `::make_tensor`。编译期类型判定 `has_dereference` 必须对 `Iterator` 成立。 [原特化第 411 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L411)

<a id="pred-faafcf8eac0f839"></a> `::make_tensor`。编译期类型判定 `has_dereference` 必须对 `Iterator` 成立。 [原特化第 409 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L409)

<a id="pred-d786122a71ef7f2"></a> `::make_tensor`。迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`。 [原特化第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_flagged.hpp#L142)

<a id="pred-47bead18af21888"></a> `::make_tensor`。迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`。 [原特化第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_flagged.hpp#L142)

<a id="pred-ee68423f4348cb5"></a> `::operator "" _c`。参数包中的元素按折叠运算逐项检查 `(('0' <= digits && digits <= '9') && ...)`。 [原特化第 521 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/integral_constant.hpp#L521)

<a id="pred-dfdd618ba4c6549"></a> `::operator "" _c`。参数包中的元素按折叠运算逐项检查 `(('0' <= digits && digits <= '9') && ...)`。 [原特化第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/integral_constant.hpp#L512)

<a id="pred-23b0eba50e919e7"></a> `::reorder_tensor`。（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<0>(LayoutDst{})`）与此项恰有一项成立：（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<1>(LayoutDst{})`）。 [原特化第 423 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L423)

<a id="pred-9a85404655417db"></a> `::reorder_tensor`。（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<0>(LayoutDst{})`）与此项恰有一项成立：（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<1>(LayoutDst{})`）。 [原特化第 431 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L431)

<a id="pred-e6590a7147ac9f2"></a> `::tile_to_shape`。条件分支 (is_static<decltype(target_shape)>::value) 生效时，调用判定 `weakly_compatible` 的结果须为真；判定实参 `block_shape, target_shape`。 [原特化第 1572 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1572)

<a id="pred-f28d4cec79da3e5"></a> `AccumLambdaIteratorSimt`。此特化执行编译期谓词 `cutlass::platform:: is_same<typename T::Layout, cutlass::layout::RowMajor>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L239)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
