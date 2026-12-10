# CUDA 的数据路径、启动配置与验收 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[BLACKWELL 算法的实际操作数](#category-9a9112e5e) · [HOPPER 算法的实际操作数](#category-294a2096a) · [PORTABLE 算法的实际操作数](#category-48e870b2a) · [SM100 算法的实际操作数](#category-14ced4b88) · [SM103 算法的实际操作数](#category-d4f1de9ea) · [SM120 算法的实际操作数](#category-9ceb6c40e) · [SM90 算法的实际操作数](#category-7d38859d0) · [BLACKWELL 调用与架构选择](#category-39860143e) · [HOPPER 调用与架构选择](#category-6dde68c7a) · [PORTABLE 调用与架构选择](#category-827dc408d) · [SM100 调用与架构选择](#category-97edc64ec) · [SM120 调用与架构选择](#category-eaacab65e) · [SM80 调用与架构选择](#category-183ae1807) · [SM90 调用与架构选择](#category-690f7c8ca)

<a id="category-9a9112e5e"></a>

## BLACKWELL 算法的实际操作数

- [BLACKWELL api · cuda-cpp（1）](blackwell-api-additional-operands-1.md)　`比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准 … Sm100BlockScaledPersistentDenseGemmKernel.kernel`

- [BLACKWELL api · cuda-cpp（2）](blackwell-api-additional-operands-2.md)　`Sm100BlockScaledPersistentDenseGemmKernel.kernel … to_underlying_arguments`

<a id="category-294a2096a"></a>

## HOPPER 算法的实际操作数

- [HOPPER api · cuda-cpp](hopper-api-additional-operands.md)　`CUTLASS_DEVICE cute::tuple〈int, int〉 get_m_block_min_max … to_underlying_arguments`

<a id="category-48e870b2a"></a>

## PORTABLE 算法的实际操作数

- [PORTABLE api · cuda-cpp（1）](portable-api-additional-operands-1.md)　`以模板标量类型表示实部和虚部，精度由该类型决定 … 生成按步长递增的逻辑下标，不需要存储整张序列`

- [PORTABLE api · cuda-cpp（2）](portable-api-additional-operands-2.md)　`接收并丢弃输出值，算法本身仍可返回计数 … 生成按步长递增的逻辑下标，不需要存储整张序列`

- [PORTABLE api · cuda-cpp（3）](portable-api-additional-operands-3.md)　`生成按步长递增的逻辑下标，不需要存储整张序列 … 计算与给定值相等的元素数`

- [PORTABLE api · cuda-cpp（4）](portable-api-additional-operands-4.md)　`计算与给定值相等的元素数 … 比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准`

- [PORTABLE api · cuda-cpp（5）](portable-api-additional-operands-5.md)　`比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准 … 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert`

- [PORTABLE api · cuda-cpp（6）](portable-api-additional-operands-6.md)　`返回最小元素的迭代器 … 声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准`

- [PORTABLE api · cuda-cpp（7）](portable-api-additional-operands-7.md)　`声明具名 NCCL 配置及默认值，运行环境覆盖时以选中值为准 … 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选`

- [PORTABLE api · cuda-cpp（8）](portable-api-additional-operands-8.md)　`登记 benchmark 的编译期类型轴，枚举不证明实际运行 … 定位首个大于目标值的元素`

- [PORTABLE api · cuda-cpp（9）](portable-api-additional-operands-9.md)　`定位首个大于目标值的元素 … 以模板标量类型表示实部和虚部，精度由该类型决定`

- [PORTABLE api · cuda-cpp（10）](portable-api-additional-operands-10.md)　`以模板标量类型表示实部和虚部，精度由该类型决定 … 按输入迭代范围逐元素应用操作，写到对应输出范围`

- [PORTABLE api · cuda-cpp（11）](portable-api-additional-operands-11.md)　`按输入迭代范围逐元素应用操作，写到对应输出范围 … 将存储表示、布局与可访问边界组合成张量视图`

- [PORTABLE api · cuda-cpp（12）](portable-api-additional-operands-12.md)　`将存储表示、布局与可访问边界组合成张量视图 … Conv2dDgrad`

- [PORTABLE api · cuda-cpp（13）](portable-api-additional-operands-13.md)　`Conv2dDgrad … Conv3dFprop`

- [PORTABLE api · cuda-cpp（14）](portable-api-additional-operands-14.md)　`Conv3dFprop … ElementTypeName〈cutlass::complex〈cutlass::tfloat32_t〉〉`

- [PORTABLE api · cuda-cpp（15）](portable-api-additional-operands-15.md)　`ElementTypeName〈cutlass::complex〈double〉〉 … NVFP4QuantizeTMAKernel.kernel`

- [PORTABLE api · cuda-cpp（16）](portable-api-additional-operands-16.md)　`NVFP4QuantizeTMAKernel.kernel … Runner::run`

- [PORTABLE api · cuda-cpp（17）](portable-api-additional-operands-17.md)　`Runner::run … TensorEqualsFunc`

- [PORTABLE api · cuda-cpp（18）](portable-api-additional-operands-18.md)　`TensorEqualsFunc … TensorSumSq`

- [PORTABLE api · cuda-cpp（19）](portable-api-additional-operands-19.md)　`TensorSumSqDiff … TestCopyWithBigIndexesHelper`

- [PORTABLE api · cuda-cpp（20）](portable-api-additional-operands-20.md)　`TestCopyWithBigIndexesHelper … TestFillTuple`

- [PORTABLE api · cuda-cpp（21）](portable-api-additional-operands-21.md)　`TestFillTuple … TestMaximumFunctional`

- [PORTABLE api · cuda-cpp（22）](portable-api-additional-operands-22.md)　`TestMerge … TestScalarLowerBoundDescendingSimple`

- [PORTABLE api · cuda-cpp（23）](portable-api-additional-operands-23.md)　`TestScalarLowerBoundDescendingSimple … TestSetDifference`

- [PORTABLE api · cuda-cpp（24）](portable-api-additional-operands-24.md)　`TestSetDifference … TestStableSortDispatchImplicit`

- [PORTABLE api · cuda-cpp（25）](portable-api-additional-operands-25.md)　`TestStableSortPermutationIterator … _Finalizer`

- [PORTABLE api · cuda-cpp（26）](portable-api-additional-operands-26.md)　`_Kernel.kernel … _get_compiled_kernel_mxfp8_swizzled`

- [PORTABLE api · cuda-cpp（27）](portable-api-additional-operands-27.md)　`_get_compiled_kernel_nvfp4 … barrier〈thread_scope_block〉::arrival_token barrier_arrive_tx`

- [PORTABLE api · cuda-cpp（28）](portable-api-additional-operands-28.md)　`barrier〈thread_scope_block〉::arrival_token barrier_arrive_tx … cast_from_double`

- [PORTABLE api · cuda-cpp（29）](portable-api-additional-operands-29.md)　`cast_from_double … checkpointing_ssu`

- [PORTABLE api · cuda-cpp（30）](portable-api-additional-operands-30.md)　`checkpointing_ssu … copy_if`

- [PORTABLE api · cuda-cpp（31）](portable-api-additional-operands-31.md)　`copy_n … device_mem_alloc`

- [PORTABLE api · cuda-cpp（32）](portable-api-additional-operands-32.md)　`device_segmented_scan_kernel … exchange`

- [PORTABLE api · cuda-cpp（33）](portable-api-additional-operands-33.md)　`exclusive_scan … gdn_verify_kernel_mtp`

- [PORTABLE api · cuda-cpp（34）](portable-api-additional-operands-34.md)　`gdn_verify_kernel_mtp … get_temporary_buffer`

- [PORTABLE api · cuda-cpp（35）](portable-api-additional-operands-35.md)　`get_tile_offset … initialize_conv3d_default_sizes`

- [PORTABLE api · cuda-cpp（36）](portable-api-additional-operands-36.md)　`initialize_conv3d_default_sizes … initialize_conv3d_vnet_medical_sizes`

- [PORTABLE api · cuda-cpp（37）](portable-api-additional-operands-37.md)　`initialize_conv3d_vnet_medical_sizes … kernel`

- [PORTABLE api · cuda-cpp（38）](portable-api-additional-operands-38.md)　`kernel_invoker … main`

- [PORTABLE api · cuda-cpp（39）](portable-api-additional-operands-39.md)　`main`

- [PORTABLE api · cuda-cpp（40）](portable-api-additional-operands-40.md)　`main`

- [PORTABLE api · cuda-cpp（41）](portable-api-additional-operands-41.md)　`main`

- [PORTABLE api · cuda-cpp（42）](portable-api-additional-operands-42.md)　`main`

- [PORTABLE api · cuda-cpp（43）](portable-api-additional-operands-43.md)　`main`

- [PORTABLE api · cuda-cpp（44）](portable-api-additional-operands-44.md)　`main … main.fn`

- [PORTABLE api · cuda-cpp（45）](portable-api-additional-operands-45.md)　`make_gather_tensor … ncclProxySaveOp`

- [PORTABLE api · cuda-cpp（46）](portable-api-additional-operands-46.md)　`ncclProxySaveOp … ncclTopoMakeVNics`

- [PORTABLE api · cuda-cpp（47）](portable-api-additional-operands-47.md)　`ncclTopoMakeVNics … operator()`

- [PORTABLE api · cuda-cpp（48）](portable-api-additional-operands-48.md)　`operator()`

- [PORTABLE api · cuda-cpp（49）](portable-api-additional-operands-49.md)　`operator()`

- [PORTABLE api · cuda-cpp（50）](portable-api-additional-operands-50.md)　`operator() … radix_sort_keys`

- [PORTABLE api · cuda-cpp（51）](portable-api-additional-operands-51.md)　`radix_sort_keys … run_selective_state_update_mtp`

- [PORTABLE api · cuda-cpp（52）](portable-api-additional-operands-52.md)　`run_selective_state_update_mtp … select`

- [PORTABLE api · cuda-cpp（53）](portable-api-additional-operands-53.md)　`select … test`

- [PORTABLE api · cuda-cpp（54）](portable-api-additional-operands-54.md)　`test … test_cuda_graph_batch_decode_with_paged_kv_cache`

- [PORTABLE api · cuda-cpp（55）](portable-api-additional-operands-55.md)　`test_cutlass_mla … test_pairs`

- [PORTABLE api · cuda-cpp（56）](portable-api-additional-operands-56.md)　`test_pairs … thrust::complex〈double〉 ccosh`

- [PORTABLE api · cuda-cpp（57）](portable-api-additional-operands-57.md)　`thrust::complex〈double〉 ccosh … validate_state_tensor`

- [PORTABLE api · cuda-cpp（58）](portable-api-additional-operands-58.md)　`value … 原行表达式；符号 allocate, backend_ctx_untyped, const, data_place, memor`

<a id="category-14ced4b88"></a>

## SM100 算法的实际操作数

- [SM100 api · cuda-cpp（1）](sm100-api-additional-operands-1.md)　`ChunkDeltaRuleFwdH.__call__ … KDAChunkwise.__call__`

- [SM100 api · cuda-cpp（2）](sm100-api-additional-operands-2.md)　`KDAChunkwise.__call__ … KDAChunkwise.kernel`

- [SM100 api · cuda-cpp（3）](sm100-api-additional-operands-3.md)　`KDAChunkwise.kernel … LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`

- [SM100 api · cuda-cpp（4）](sm100-api-additional-operands-4.md)　`LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc … to_underlying_arguments`

<a id="category-d4f1de9ea"></a>

## SM103 算法的实际操作数

- [SM103 api · cuda-cpp](sm103-api-additional-operands.md)　`Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes … dispatchNVFP4xNVFP4GemmClusterShapeSm103`

<a id="category-9ceb6c40e"></a>

## SM120 算法的实际操作数

- [SM120 api · cuda-cpp](sm120-api-additional-operands.md)　`以 TMA 完成记账衔接生产者和消费者 … producer_commit`

<a id="category-7d38859d0"></a>

## SM90 算法的实际操作数

- [SM90 api · cuda-cpp](sm90-api-additional-operands.md)　`CPDeltaRuleFixupSm90.kernel … sm90_k_grouped_fp8_gemm_1d1d`

<a id="category-39860143e"></a>

## BLACKWELL 调用与架构选择

- [BLACKWELL api 源码用法](blackwell-api-source-usage.md)　`blackwell_fmha_plan`

- [BLACKWELL contracts 源码用法](blackwell-contracts-source-usage.md)　`to_underlying_arguments`

<a id="category-6dde68c7a"></a>

## HOPPER 调用与架构选择

- [HOPPER contracts 源码用法](hopper-contracts-source-usage.md)　`gflops`

<a id="category-827dc408d"></a>

## PORTABLE 调用与架构选择

- [PORTABLE api 源码用法（1）](portable-api-source-usage-1.md)　`通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定 … test`

- [PORTABLE api 源码用法（2）](portable-api-source-usage-2.md)　`test … rasCollConnsInit`

- [PORTABLE api 源码用法（3）](portable-api-source-usage-3.md)　`rasCollConnsMerge … operator()`

- [PORTABLE api 源码用法（4）](portable-api-source-usage-4.md)　`operator() … ncclTopoGetSystemFromXml`

- [PORTABLE api 源码用法（5）](portable-api-source-usage-5.md)　`ncclTopoGetSystemFromXml … TestTransformExclusiveScanDispatchImplicit`

- [PORTABLE api 源码用法（6）](portable-api-source-usage-6.md)　`TestTransformExclusiveScanDispatchImplicit … set_symmetric_difference_by_key`

- [PORTABLE api 源码用法（7）](portable-api-source-usage-7.md)　`set_symmetric_difference_by_key … TestUniformDecomposition`

- [PORTABLE api 源码用法（8）](portable-api-source-usage-8.md)　`TestUniformDecomposition … TestMergeDispatchImplicit`

- [PORTABLE api 源码用法（9）](portable-api-source-usage-9.md)　`TestMergeDispatchImplicit … TestUninitializedFillNDispatchExplicit`

- [PORTABLE api 源码用法（10）](portable-api-source-usage-10.md)　`TestUninitializedFillNDispatchImplicit … test_shared`

- [PORTABLE api 源码用法（11）](portable-api-source-usage-11.md)　`_CCCL_HOST_DEVICE mismatch … operator()`

- [PORTABLE api 源码用法（12）](portable-api-source-usage-12.md)　`operator() … TestSetIntersectionKeyValue`

- [PORTABLE api 源码用法（13）](portable-api-source-usage-13.md)　`TestSetIntersectionKeyValue … 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步`

- [PORTABLE api 源码用法（14）](portable-api-source-usage-14.md)　`将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步 … test_empty_property_set`

- [PORTABLE api 源码用法（15）](portable-api-source-usage-15.md)　`test_empty_property_set … 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界`

- [PORTABLE api 源码用法（16）](portable-api-source-usage-16.md)　`容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界 … TestEqualDispatchExplicit`

- [PORTABLE api 源码用法（17）](portable-api-source-usage-17.md)　`TestEqualDispatchExplicit … TestReplaceCopyIf`

- [PORTABLE api 源码用法（18）](portable-api-source-usage-18.md)　`TestReplaceCopyIfToDiscardIterator … test`

- [PORTABLE api 源码用法（19）](portable-api-source-usage-19.md)　`test … ncclIbPortRecoveryHandleCompletionSender`

- [PORTABLE api 源码用法（20）](portable-api-source-usage-20.md)　`ncclIbPortRecoveryHandleCompletionSender … TestMallocDispatchExplicit`

- [PORTABLE api 源码用法（21）](portable-api-source-usage-21.md)　`TestFreeDispatchExplicit … operator()`

- [PORTABLE api 源码用法（22）](portable-api-source-usage-22.md)　`operator()`

- [PORTABLE api 源码用法（23）](portable-api-source-usage-23.md)　`operator()`

- [PORTABLE api 源码用法（24）](portable-api-source-usage-24.md)　`operator() … 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储`

- [PORTABLE api 源码用法（25）](portable-api-source-usage-25.md)　`容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储 … shuffle`

- [PORTABLE api 源码用法（26）](portable-api-source-usage-26.md)　`shuffle_copy … test_pp_arity`

- [PORTABLE api 源码用法（27）](portable-api-source-usage-27.md)　`test_pp_arity … TestForEachNDispatchImplicit`

- [PORTABLE api 源码用法（28）](portable-api-source-usage-28.md)　`TestForEachNDispatchImplicit … is_normal`

- [PORTABLE api 源码用法（29）](portable-api-source-usage-29.md)　`容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界 … operator()`

- [PORTABLE api 源码用法（30）](portable-api-source-usage-30.md)　`operator()`

- [PORTABLE api 源码用法（31）](portable-api-source-usage-31.md)　`TestTupleSwap … TestSetUnionDispatchImplicit`

- [PORTABLE api 源码用法（32）](portable-api-source-usage-32.md)　`TestSetUnionSimple … 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界`

- [PORTABLE api 源码用法（33）](portable-api-source-usage-33.md)　`容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界 … proxyProgressInit`

- [PORTABLE api 源码用法（34）](portable-api-source-usage-34.md)　`proxyConnInit … flagged`

- [PORTABLE api 源码用法（35）](portable-api-source-usage-35.md)　`flagged … CDeleter`

- [PORTABLE api 源码用法（36）](portable-api-source-usage-36.md)　`~CDeleter … sort_on_device`

- [PORTABLE api 源码用法（37）](portable-api-source-usage-37.md)　`启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert … 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步`

- [PORTABLE api 源码用法（38）](portable-api-source-usage-38.md)　`将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步 … TestSetSymmetricDifferenceByKeyMultiset`

- [PORTABLE api 源码用法（39）](portable-api-source-usage-39.md)　`TestSetSymmetricDifferenceByKeyMultiset … TestVectorData`

- [PORTABLE api 源码用法（40）](portable-api-source-usage-40.md)　`TestVectorData … TestVectorEquality`

- [PORTABLE api 源码用法（41）](portable-api-source-usage-41.md)　`TestVectorEquality … TestVectorContainingLargeType`

- [PORTABLE api 源码用法（42）](portable-api-source-usage-42.md)　`TestVectorContainingLargeType … TestSetUnionByKeyMultiset`

- [PORTABLE api 源码用法（43）](portable-api-source-usage-43.md)　`TestSetUnionByKeyMultiset … TestSetIntersection`

- [PORTABLE api 源码用法（44）](portable-api-source-usage-44.md)　`TestSetIntersection … 由 CUDAX 测试驱动核对该谓词`

- [PORTABLE api 源码用法（45）](portable-api-source-usage-45.md)　`由 CUDAX 测试驱动核对该谓词 … TestDisjointPool`

- [PORTABLE api 源码用法（46）](portable-api-source-usage-46.md)　`TestDisjointPool … test`

- [PORTABLE api 源码用法（47）](portable-api-source-usage-47.md)　`test … transpose`

- [PORTABLE api 源码用法（48）](portable-api-source-usage-48.md)　`scan_horizontally … TestMismatchDispatchExplicit`

- [PORTABLE api 源码用法（49）](portable-api-source-usage-49.md)　`TestMismatchDispatchImplicit … ncclIbCloseSend`

- [PORTABLE api 源码用法（50）](portable-api-source-usage-50.md)　`ncclIbCloseRecv … random_samples`

- [PORTABLE api 源码用法（51）](portable-api-source-usage-51.md)　`reduce_indices_ … TestFillWithNonTrivialAssignment`

- [PORTABLE api 源码用法（52）](portable-api-source-usage-52.md)　`TestFillWithNonTrivialAssignment … TestSortDescendingKeyValue`

- [PORTABLE api 源码用法（53）](portable-api-source-usage-53.md)　`TestSortDescendingKeyValue … ncclGinIbP2PBarrier`

- [PORTABLE api 源码用法（54）](portable-api-source-usage-54.md)　`ncclGinIbConnect … TestMinElementWithBigIndexesHelper`

- [PORTABLE api 源码用法（55）](portable-api-source-usage-55.md)　`~cublasLtGemmExDispatcher … TestVectorManipulation`

- [PORTABLE api 源码用法（56）](portable-api-source-usage-56.md)　`TestVectorManipulation … TestFindWithBigIndexesHelper`

- [PORTABLE api 源码用法（57）](portable-api-source-usage-57.md)　`TestFindWithBigIndexesHelper … TestCopyMatchingTypes`

- [PORTABLE api 源码用法（58）](portable-api-source-usage-58.md)　`TestCopyMatchingTypes … ncclRegisterCollBuffers`

- [PORTABLE api 源码用法（59）](portable-api-source-usage-59.md)　`operator() … test_any_pointers_from_derived_to_base_conversions`

- [PORTABLE api 源码用法（60）](portable-api-source-usage-60.md)　`test_any_pointers_from_derived_to_base_conversions … get_current_device`

- [PORTABLE api 源码用法（61）](portable-api-source-usage-61.md)　`get_compute_capability … TestRemoveIfStencil`

- [PORTABLE api 源码用法（62）](portable-api-source-usage-62.md)　`TestRemoveIfStencil … _CCCL_CATCH`

- [PORTABLE api 源码用法（63）](portable-api-source-usage-63.md)　`_CCCL_CATCH … ncclGroupEndInternal`

- [PORTABLE api 源码用法（64）](portable-api-source-usage-64.md)　`ncclGroupEndInternal … test`

- [PORTABLE api 源码用法（65）](portable-api-source-usage-65.md)　`test … 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert`

- [PORTABLE api 源码用法（66）](portable-api-source-usage-66.md)　`insert … test_rank2_layout_stride`

- [PORTABLE api 源码用法（67）](portable-api-source-usage-67.md)　`test_rank2_layout_stride … operator()`

- [PORTABLE api 源码用法（68）](portable-api-source-usage-68.md)　`operator() … test`

- [PORTABLE api 源码用法（69）](portable-api-source-usage-69.md)　`test`

- [PORTABLE api 源码用法（70）](portable-api-source-usage-70.md)　`test … uniform`

- [PORTABLE api 源码用法（71）](portable-api-source-usage-71.md)　`登记 benchmark 的编译期类型轴，枚举不证明实际运行 … 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储`

- [PORTABLE api 源码用法（72）](portable-api-source-usage-72.md)　`容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储 … TestMergeSortKeyValue`

- [PORTABLE api 源码用法（73）](portable-api-source-usage-73.md)　`TestMergeSortKeyValue … operator()`

- [PORTABLE api 源码用法（74）](portable-api-source-usage-74.md)　`operator() … main`

- [PORTABLE api 源码用法（75）](portable-api-source-usage-75.md)　`main … TestGenerateDispatchImplicit`

- [PORTABLE api 源码用法（76）](portable-api-source-usage-76.md)　`TestGenerateDispatchImplicit … ncclTopoPostset`

- [PORTABLE api 源码用法（77）](portable-api-source-usage-77.md)　`ncclTopoPostset … 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界`

- [PORTABLE api 源码用法（78）](portable-api-source-usage-78.md)　`容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储 … ncclNet_init`

- [PORTABLE api 源码用法（79）](portable-api-source-usage-79.md)　`ncclCollNet_init … ncclProfiler_init`

- [PORTABLE api 源码用法（80）](portable-api-source-usage-80.md)　`test_ctor … operator()`

- [PORTABLE api 源码用法（81）](portable-api-source-usage-81.md)　`operator() … TestInclusiveScanByKeyDispatchImplicit`

- [PORTABLE api 源码用法（82）](portable-api-source-usage-82.md)　`TestInclusiveScanByKeyDispatchImplicit … sendToRoot`

- [PORTABLE api 源码用法（83）](portable-api-source-usage-83.md)　`sendToRoot … ncclCollNet_init`

- [PORTABLE api 源码用法（84）](portable-api-source-usage-84.md)　`TestUniqueDispatchExplicit … nondeterministic_sum`

- [PORTABLE api 源码用法（85）](portable-api-source-usage-85.md)　`nondeterministic_sum … get_threadblock_offset`

- [PORTABLE contracts 源码用法（1）](portable-contracts-source-usage-1.md)　`_get_device_compute_capability.drv_api … detail/dependent_false.hpp`

- [PORTABLE contracts 源码用法（2）](portable-contracts-source-usage-2.md)　`detail/dependent_false.hpp … type_hint.py`

<a id="category-97edc64ec"></a>

## SM100 调用与架构选择

- [SM100 api 源码用法](sm100-api-source-usage.md)　`ChunkKDAFwdIntra … ChunkKDAFwdRecompWU`

- [SM100 contracts 源码用法](sm100-contracts-source-usage.md)　`Sm100AuxLoadImpl.get_smem_size … nv_bfloat162 fp8x2_to_bf16x2_with_scale`

<a id="category-eaacab65e"></a>

## SM120 调用与架构选择

- [SM120 contracts 源码用法](sm120-contracts-source-usage.md)　`sm120_common.inl`

<a id="category-183ae1807"></a>

## SM80 调用与架构选择

- [SM80 api 源码用法](sm80-api-source-usage.md)　`BatchDecodeWithPagedKVCachePlanMLA … BatchDecodeWithPagedKVCacheRunMLA`

<a id="category-690f7c8ca"></a>

## SM90 调用与架构选择

- [SM90 api 源码用法](sm90-api-source-usage.md)　`main … BatchMLAPagedAttentionSM90Run`

[返回CUDA 的数据路径、启动配置与验收 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
