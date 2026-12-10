# CUTLASS · 怎样定位 SM80 和 SM90 的编译断言 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[BLACKWELL 源码中的配置、输入和验收](#category-2797aa103) · [HOPPER 源码中的配置、输入和验收](#category-c81fd6164) · [PORTABLE 源码中的配置、输入和验收](#category-ad8ee0625) · [SM100 源码中的配置、输入和验收](#category-d9935fe34) · [SM120 源码中的配置、输入和验收](#category-261ba1053) · [SM50 源码中的配置、输入和验收](#category-ba699996b) · [SM60 源码中的配置、输入和验收](#category-e7eab413f) · [SM61 源码中的配置、输入和验收](#category-df7403e40) · [SM70 源码中的配置、输入和验收](#category-2d0674909) · [SM75 源码中的配置、输入和验收](#category-14216d3a2) · [SM80 源码中的配置、输入和验收](#category-4df04178c) · [SM89 源码中的配置、输入和验收](#category-e089fb2dc) · [SM90 源码中的配置、输入和验收](#category-907c823e8) · [HOPPER 算法的实际操作数](#category-294a2096a) · [PORTABLE 算法的实际操作数](#category-48e870b2a) · [OTHER 编译开关与架构分发](#category-b5044fbcc) · [SM103 编译开关与架构分发](#category-ea65f3a73) · [BLACKWELL 调用与架构选择](#category-39860143e) · [HOPPER 调用与架构选择](#category-6dde68c7a) · [PORTABLE 调用与架构选择](#category-827dc408d) · [SM100 调用与架构选择](#category-97edc64ec) · [SM103 调用与架构选择](#category-7918cfdc5)

<a id="category-2797aa103"></a>

## BLACKWELL 源码中的配置、输入和验收

- [BLACKWELL target 条件](blackwell-target-source-conditions.md)　`::dispatch … ::plan_kernel`

<a id="category-c81fd6164"></a>

## HOPPER 源码中的配置、输入和验收

- [HOPPER target 条件](hopper-target-source-conditions.md)　`utils … enable_sm90::operator()`

<a id="category-ad8ee0625"></a>

## PORTABLE 源码中的配置、输入和验收

- [PORTABLE target 条件（1）](portable-target-source-conditions-1.md)　`uint128 … config`

- [PORTABLE target 条件（2）](portable-target-source-conditions-2.md)　`cudawrap … utils`

- [PORTABLE target 条件（3）](portable-target-source-conditions-3.md)　`utils … ::__nv_bfloat16 bf16hsub`

- [PORTABLE target 条件（4）](portable-target-source-conditions-4.md)　`::__nv_bfloat16 cuda_max … ::cvt_warp_fp16_to_fp4`

- [PORTABLE target 条件（5）](portable-target-source-conditions-5.md)　`::cvt_warp_fp8_to_fp4 … ::launch_fast_topk_clusters_exact_ragged_transform`

- [PORTABLE target 条件（6）](portable-target-source-conditions-6.md)　`::ld_acquire … ::operator++`

- [PORTABLE target 条件（7）](portable-target-source-conditions-7.md)　`::operator++ … ::operator〉=`

- [PORTABLE target 条件（8）](portable-target-source-conditions-8.md)　`::operator〉= … ArrayMaximum〈bfloat16_t, ElementsPerAccess〉::operator()`

- [PORTABLE target 条件（9）](portable-target-source-conditions-9.md)　`ArrayMaximum〈bfloat16_t, ElementsPerAccess〉::operator() … MmaTensorOp`

- [PORTABLE target 条件（10）](portable-target-source-conditions-10.md)　`MmaTensorOp … RunWorkColl〈ncclFuncAllReduce, T, RedOp, NCCL_ALGO_TREE, NCCL_PR`

- [PORTABLE target 条件（11）](portable-target-source-conditions-11.md)　`RunWorkColl〈ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_PAT, NCCL … half_t::convert`

- [PORTABLE target 条件（12）](portable-target-source-conditions-12.md)　`half_t::convert … multiply_add〈Array〈bfloat16_t, N〉, Array〈bfloat16_t, N〉, Array〈b`

- [PORTABLE target 条件（13）](portable-target-source-conditions-13.md)　`multiply_add〈Array〈bfloat16_t, N〉, Array〈bfloat16_t, N〉, Array〈b … reciprocal_approximate〈cutlass::float_ue8m0_t〉::guarded_multiply`

- [PORTABLE target 条件（14）](portable-target-source-conditions-14.md)　`reciprocal_approximate〈cutlass::float_ue8m0_t〉::guarded_multiply … vec_t`

<a id="category-d9935fe34"></a>

## SM100 源码中的配置、输入和验收

- [SM100 target 条件](sm100-target-source-conditions.md)　`::KernelTemplate〈D_QK〉::sparse_attn_fwd_kernel_devfunc … Sm100FmhaFwdKernelTmaWarpspecialized::operator()`

<a id="category-261ba1053"></a>

## SM120 源码中的配置、输入和验收

- [SM120 target 条件](sm120-target-source-conditions.md)　`::compute_sm120_cutlass_group_gemm_args … ::compute_sm120_cutlass_nvfp4_group_gemm_args`

<a id="category-ba699996b"></a>

## SM50 源码中的配置、输入和验收

- [SM50 target 条件](sm50-target-source-conditions.md)　`copy_sm50 … MmaGeneric::operator()`

<a id="category-e7eab413f"></a>

## SM60 源码中的配置、输入和验收

- [SM60 target 条件](sm60-target-source-conditions.md)　`::operator() … Mma〈 gemm::GemmShape〈2,1,1〉, 1, half_t, LayoutA, half_t, LayoutB`

<a id="category-df7403e40"></a>

## SM61 源码中的配置、输入和验收

- [SM61 target 条件](sm61-target-source-conditions.md)　`mma_sm61 … Mma〈 gemm::GemmShape〈1,1,4〉, 1, int8_t, LayoutA, int8_t, LayoutB`

<a id="category-2d0674909"></a>

## SM70 源码中的配置、输入和验收

- [SM70 target 条件](sm70-target-source-conditions.md)　`mma_sm70`

<a id="category-14216d3a2"></a>

## SM75 源码中的配置、输入和验收

- [SM75 target 条件](sm75-target-source-conditions.md)　`copy_sm75 … mma_sm75`

<a id="category-4df04178c"></a>

## SM80 源码中的配置、输入和验收

- [SM80 target 条件](sm80-target-source-conditions.md)　`trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80 … mma_sm80`

<a id="category-e089fb2dc"></a>

## SM89 源码中的配置、输入和验收

- [SM89 target 条件](sm89-target-source-conditions.md)　`sm89_utils … mma_sparse_sm89`

<a id="category-907c823e8"></a>

## SM90 源码中的配置、输入和验收

- [SM90 target 条件](sm90-target-source-conditions.md)　`cluster_sm90 … cute`

<a id="category-294a2096a"></a>

## HOPPER 算法的实际操作数

- [HOPPER target · cuda-cpp](hopper-target-additional-operands.md)　`该预处理段中的具名配置为 FLASHINFER_ATTENTION_HOPPER_TILE_SCHEDULER_CUH_ … 该预处理段中的具名配置为 FLASHINFER_ATTENTION_HOPPER_VARIANTS_CUH_`

<a id="category-48e870b2a"></a>

## PORTABLE 算法的实际操作数

- [PORTABLE target · cuda-cpp（1）](portable-target-additional-operands-1.md)　`该预处理段中的具名配置为 CUTLASS_HOST_DEVICE, CUTLASS_DEVICE … 本处由 _CCCL_CUDA_COMPILATION 的编译环境判定 决定候选分支是否可见`

- [PORTABLE target · cute-cpp（1）](../cute-cpp/portable-target-additional-operands-1.md)　`该预处理段中的具名配置为 CUTE_ARCH_MMA_SM90A_ENABLED … 该预处理段中的具名配置为 CUTE_ARCH_TMA_SM90_ENABLED`

- [PORTABLE target · cuda-cpp（2）](portable-target-additional-operands-2.md)　`本处由 _CCCL_CUDA_COMPILATION 的编译环境判定 决定候选分支是否可见 … ::cuda::std::uint32_t bfind_shiftamt`

- [PORTABLE target · cute-cpp（2）](../cute-cpp/portable-target-additional-operands-2.md)　`该预处理段中的具名配置为 CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED … 该预处理段中的具名配置为 CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED`

- [PORTABLE target · cuda-cpp（3）](portable-target-additional-operands-3.md)　`::cuda::std::uint32_t bmsk_clamp … trap`

<a id="category-b5044fbcc"></a>

## OTHER 编译开关与架构分发

- [按精确目标看选择条件 other-targets](other-targets-target-selector-sites.md)　`此处分支对 sm_version == 103 使用 else if (gemm_config.sm_version ==  … 此处分支对 arch == 103 使用 if op.arch == 103 的判断；它仅在调用到该函数或选中相应模板时起`

<a id="category-ea65f3a73"></a>

## SM103 编译开关与架构分发

- [按精确目标看选择条件 sm103（1）](sm103-target-selector-sites-1.md)　`条件 defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined … 预处理判断 #if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED) 决定源码是否进入该目标`

- [按精确目标看选择条件 sm103（2）](sm103-target-selector-sites-2.md)　`构建把 90_sm103_fp4_ultra_grouped_gemm.cu 纳入 sm103 的候选 … 条件 defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined`

- [按精确目标看选择条件 sm103（3）](sm103-target-selector-sites-3.md)　`条件 (defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; CUDA_ARCH_F … 此处分支对 sm103 使用 if constexpr (PrefetchType != cutlass::sm103::d`

- [按精确目标看选择条件 sm103（4）](sm103-target-selector-sites-4.md)　`此处分支对 sm103 使用 if constexpr (PrefetchType != cutlass::sm103::d … 此库把目标名 sm_103 与本地架构枚举/数值 sm_103 关联`

- [按精确目标看选择条件 sm103（5）](sm103-target-selector-sites-5.md)　`此库把目标名 sm_103a 与本地架构枚举/数值 sm_103a 关联 … 该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, PtrArrayMxNvf4Ultr`

- [按精确目标看选择条件 sm103（6）](sm103-target-selector-sites-6.md)　`该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, PtrArrayMxNvf4Ultr … 该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, MxNvf4UltraTmaWarp`

- [按精确目标看选择条件 sm103（7）](sm103-target-selector-sites-7.md)　`该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, MxNvf4UltraTmaWarp`

- [按精确目标看选择条件 sm103（8）](sm103-target-selector-sites-8.md)　`该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, MxNvf4UltraTmaWarp … 该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, PtrArrayMxNvf4Ultr`

- [按精确目标看选择条件 sm103（9）](sm103-target-selector-sites-9.md)　`该版在 Sm103 的选择器/实例表中出现 KernelScheduleType, PtrArrayMxNvf4Ultr … 构建把 cutlass_test_unit_gemm_device_tensorop_sm103_2sm_256x128 纳入`

- [按精确目标看选择条件 sm103（10）](sm103-target-selector-sites-10.md)　`构建把 sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu 纳入 sm103 … 该版在 Sm103 的选择器/实例表中出现 OpClassBlockScaledTensorOp`

- [按精确目标看选择条件 sm103（11）](sm103-target-selector-sites-11.md)　`该版在 Sm103 的选择器/实例表中出现 KernelTmaWarpSpecialized1SmBlockScaledMx … 该版在 Sm103 的选择器/实例表中出现 OpClassBlockScaledTensorOp`

- [按精确目标看选择条件 sm103（12）](sm103-target-selector-sites-12.md)　`该版在 Sm103 的选择器/实例表中出现 KernelPtrArrayTmaWarpSpecialized1SmBlock … 该版在 Sm103 的选择器/实例表中出现 OpClassBlockScaledTensorOp`

- [按精确目标看选择条件 sm103（13）](sm103-target-selector-sites-13.md)　`该版在 Sm103 的选择器/实例表中出现 KernelPtrArrayTmaWarpSpecialized2SmBlock … 此库把目标名 Sm103 与本地架构枚举/数值 Sm103 关联`

<a id="category-39860143e"></a>

## BLACKWELL 调用与架构选择

- [BLACKWELL target 源码用法](blackwell-target-source-usage.md)　`编译分支提到 SM103：#if (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#`

<a id="category-6dde68c7a"></a>

## HOPPER 调用与架构选择

- [HOPPER target 源码用法](../cute-dsl/hopper-target-source-usage.md)　`config.default_SMs[__file__]`

<a id="category-827dc408d"></a>

## PORTABLE 调用与架构选择

- [PORTABLE target 源码用法](../cute-cpp/portable-target-source-usage.md)　`编译分支提到 SM103A：#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#1 … 编译分支提到 SM103：#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124`

- [PORTABLE target 源码用法（1）](portable-target-source-usage-1.md)　`构建清单在 sm103 相关位置登记 cutlass_test_unit_gemm_device_tensorop_sm10 … 编译分支提到 SM103A,SM103：#if (!defined(CUTLASS_ARCH_MMA_SM103A_ENAB`

- [PORTABLE target 源码用法（2）](portable-target-source-usage-2.md)　`编译分支提到 SM103F：#if (!defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) & … 构建清单在 sm103 相关位置登记 90_sm103_fp4_ultra_grouped_gemm`

<a id="category-97edc64ec"></a>

## SM100 调用与架构选择

- [SM100 target 源码用法](../cute-dsl/sm100-target-source-usage.md)　`config.default_SMs[__file__]`

<a id="category-7918cfdc5"></a>

## SM103 调用与架构选择

- [SM103 target 源码用法](sm103-target-source-usage.md)　`编译分支提到 SM103：#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`

[返回CUTLASS 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)
