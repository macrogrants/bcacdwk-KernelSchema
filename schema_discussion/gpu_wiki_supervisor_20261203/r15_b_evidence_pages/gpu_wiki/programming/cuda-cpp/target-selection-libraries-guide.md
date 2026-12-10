# CUTLASS · 怎样定位 SM80 和 SM90 的编译断言 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[HOPPER 复合谓词与特化条件](#category-5237c7ea0) · [PORTABLE 复合谓词与特化条件](#category-956856639) · [SM100 复合谓词与特化条件](#category-b41b573db) · [SM103 复合谓词与特化条件](#category-0d536c900) · [SM120 复合谓词与特化条件](#category-51fd5f3fe) · [SM50 复合谓词与特化条件](#category-f7c6d973a) · [SM60 复合谓词与特化条件](#category-56bdf4d41) · [SM70 复合谓词与特化条件](#category-3dadc0e84) · [SM72 复合谓词与特化条件](#category-63765599e) · [SM75 复合谓词与特化条件](#category-b89217534) · [SM80 复合谓词与特化条件](#category-d6ede8d8e) · [SM90 复合谓词与特化条件](#category-767a0c528) · [BLACKWELL 编译断言与可接受的形状](#category-077de0d4e) · [HOPPER 编译断言与可接受的形状](#category-12878772f) · [PORTABLE 编译断言与可接受的形状](#category-c717e5447) · [SM100 编译断言与可接受的形状](#category-6d2fbf8d6) · [SM103 编译断言与可接受的形状](#category-7b6b79958) · [SM120 编译断言与可接受的形状](#category-62ce361ee) · [SM60 编译断言与可接受的形状](#category-152dc6c17) · [SM70 编译断言与可接受的形状](#category-8ccaedf44) · [SM75 编译断言与可接受的形状](#category-813dcaf13) · [SM80 编译断言与可接受的形状](#category-a9d89cbcc) · [SM89 编译断言与可接受的形状](#category-a75d9b18f) · [SM90 编译断言与可接受的形状](#category-8315e9053)

<a id="category-5237c7ea0"></a>

## HOPPER 复合谓词与特化条件

- [HOPPER attention 复合门禁](hopper-attention-conditional-types.md)　`utils … Mask::apply`

- [HOPPER collective 复合门禁](hopper-collective-conditional-types.md)　`builder … ExampleRunner`

<a id="category-956856639"></a>

## PORTABLE 复合谓词与特化条件

- [PORTABLE attention 复合门禁](portable-attention-conditional-types.md)　`subbyte_reference … sparse_ptr`

- [PORTABLE collective 复合门禁](portable-collective-conditional-types.md)　`::check_input_datatypes … ::select_instr`

- [PORTABLE conv 复合门禁（1）](portable-conv-conditional-types-1.md)　`::main … NumericArrayConverter〈cutlass::bfloat16_t, cutlass::uint2b_t, N,`

- [PORTABLE conv 复合门禁（2）](portable-conv-conditional-types-2.md)　`NumericArrayConverter〈cutlass::bfloat16_t, cutlass::uint2b_t, N, … VectorizedConverter::convert_helper`

- [PORTABLE copy 复合门禁](portable-copy-conditional-types.md)　`basic … ::test_copy_constructor`

- [PORTABLE cub 复合门禁（1）](portable-cub-conditional-types-1.md)　`catch2_test_device_transform … WarpExchangeSmem::namespace`

- [PORTABLE cub 复合门禁（2）](portable-cub-conditional-types-2.md)　`WarpLoad … total_num_items_guarantee::dispatch_batched_topk::invoke_fixed_s`

- [PORTABLE epilogue 复合门禁](portable-epilogue-conditional-types.md)　`linear_combination_clamp … PredicatedTileIterator`

- [PORTABLE gemm 复合门禁（1）](portable-gemm-conditional-types-1.md)　`dist_gemm_kernel_wrapper … AccumLambdaIteratorSimt`

- [PORTABLE gemm 复合门禁（2）](portable-gemm-conditional-types-2.md)　`AccumLambdaIteratorSimt … NumericArrayConverter〈cutlass::bfloat16_t, cutlass::uint4b_t, N,`

- [PORTABLE gemm 复合门禁（3）](portable-gemm-conditional-types-3.md)　`NumericArrayConverter〈cutlass::half_t, cutlass::float_e2m1_t, N, … sparse_ptr`

- [PORTABLE mma 复合门禁（1）](portable-mma-conditional-types-1.md)　`DefaultMma … MmaSimtTileIterator`

- [PORTABLE mma 复合门禁（2）](portable-mma-conditional-types-2.md)　`MmaSimtTileIterator … Policy`

- [PORTABLE nccl 复合门禁](portable-nccl-conditional-types.md)　`::copyGlobalShared_WarpUnrolled … ncclCoopTile`

- [PORTABLE primitives 复合门禁（1）](portable-primitives-conditional-types-1.md)　`type_list.pass … event_smoke`

- [PORTABLE primitives 复合门禁（2）](portable-primitives-conditional-types-2.md)　`event_smoke … type_list.pass`

- [PORTABLE primitives 复合门禁（3）](portable-primitives-conditional-types-3.md)　`type_list.pass`

- [PORTABLE primitives 复合门禁（4）](portable-primitives-conditional-types-4.md)　`type_list.pass … test_range`

- [PORTABLE primitives 复合门禁（5）](portable-primitives-conditional-types-5.md)　`test_range … ::UnorderedContainerDeductionGuidesSfinaeAway`

- [PORTABLE primitives 复合门禁（6）](portable-primitives-conditional-types-6.md)　`::UnorderedContainerDeductionGuidesSfinaeAway … ::complement`

- [PORTABLE primitives 复合门禁（7）](portable-primitives-conditional-types-7.md)　`::complement … ::operator""_u128`

- [PORTABLE primitives 复合门禁（8）](portable-primitives-conditional-types-8.md)　`::operator() … ::test`

- [PORTABLE primitives 复合门禁（9）](portable-primitives-conditional-types-9.md)　`::test`

- [PORTABLE primitives 复合门禁（10）](portable-primitives-conditional-types-10.md)　`::test … ::test_discard`

- [PORTABLE primitives 复合门禁（11）](portable-primitives-conditional-types-11.md)　`::test_distribution … ::test_ext_nv_fp`

- [PORTABLE primitives 复合门禁（12）](portable-primitives-conditional-types-12.md)　`::test_ext_nv_fp … ::test_is_not_floating_point`

- [PORTABLE primitives 复合门禁（13）](portable-primitives-conditional-types-13.md)　`::test_kernel … ::test_query_signatures`

- [PORTABLE primitives 复合门禁（14）](portable-primitives-conditional-types-14.md)　`::test_query_signatures … ::test_std_fp`

- [PORTABLE primitives 复合门禁（15）](portable-primitives-conditional-types-15.md)　`::test_std_fp … Detail`

- [PORTABLE primitives 复合门禁（16）](portable-primitives-conditional-types-16.md)　`Detail … SimtPolicy`

- [PORTABLE primitives 复合门禁（17）](portable-primitives-conditional-types-17.md)　`SimtPolicy … uninitialized_buffer`

- [PORTABLE reduce 复合门禁](portable-reduce-conditional-types.md)　`segmented_reduce … WarpReduceShfl::namespace`

- [PORTABLE thrust 复合门禁（1）](portable-thrust-conditional-types-1.md)　`counting_iterator … ::TestTaggedReferenceCompare`

- [PORTABLE thrust 复合门禁（2）](portable-thrust-conditional-types-2.md)　`::TestTaggedReferenceCompare … TestRadixSortDispatch`

<a id="category-b41b573db"></a>

## SM100 复合谓词与特化条件

- [SM100 collective 复合门禁（1）](sm100-collective-conditional-types-1.md)　`sm100_blockscaled_sparse_umma_builder`

- [SM100 collective 复合门禁（2）](sm100-collective-conditional-types-2.md)　`sm100_blockscaled_umma_builder … sm100_blockscaled_mma_warpspecialized`

- [SM100 collective 复合门禁（3）](sm100-collective-conditional-types-3.md)　`sm100_blockscaled_mma_warpspecialized … ::check_input_datatypes`

- [SM100 collective 复合门禁（4）](sm100-collective-conditional-types-4.md)　`::check_input_datatypes … Sm100FmhaLoadTmaWarpspecialized::to_underlying_arguments`

- [SM100 copy 复合门禁](sm100-copy-conditional-types.md)　`Copy_Traits〈SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_〉::get_ … Copy_Traits〈SM100_TMA_STORE_2D_SCATTER4, NumBitsPerTMA, AuxParam`

- [SM100 epilogue 复合门禁](sm100-epilogue-conditional-types.md)　`sm100_builder … Sm100TmaBuilderImpl::fusion_callbacks`

- [SM100 gemm 复合门禁](sm100-gemm-conditional-types.md)　`sm100_gemm_array_tma_warpspecialized … MakeTensor〈UMMA::sparse_smem_desc〈MajorMode〉〉::operator()`

- [SM100 mma 复合门禁](sm100-mma-conditional-types.md)　`mma_traits_sm100 … MakeTensor〈UMMA::sparse_smem_desc〈MajorMode〉〉::operator()`

- [SM100 primitives 复合门禁](sm100-primitives-conditional-types.md)　`Copy_Traits〈SM100_TMA_2SM_LOAD_NOSPLIT, NumBitsPerTMA, AuxParams … KernelTemplate`

<a id="category-0d536c900"></a>

## SM103 复合谓词与特化条件

- [SM103 collective 复合门禁](sm103-collective-conditional-types.md)　`sm103_blockscaled_umma_builder … sm103_blockscaled_mma_warpspecialized`

<a id="category-51fd5f3fe"></a>

## SM120 复合谓词与特化条件

- [SM120 collective 复合门禁（1）](sm120-collective-conditional-types-1.md)　`sm120_blockscaled_mma_builder … sm120_blockwise_mma_builder`

- [SM120 collective 复合门禁（2）](sm120-collective-conditional-types-2.md)　`sm120_blockwise_mma_builder … sm120_blockscaled_mma_builder`

- [SM120 copy 复合门禁](sm120-copy-conditional-types.md)　`::copy`

- [SM120 epilogue 复合门禁](sm120-epilogue-conditional-types.md)　`::copy_with_bounds_check … Sm120BlockScaleFactorRowStore::get_consumer_store_callbacks`

<a id="category-f7c6d973a"></a>

## SM50 复合谓词与特化条件

- [SM50 mma 复合门禁](sm50-mma-conditional-types.md)　`DefaultMmaCore`

<a id="category-56bdf4d41"></a>

## SM60 复合谓词与特化条件

- [SM60 gemm 复合门禁](sm60-gemm-conditional-types.md)　`Mma_HFMA2`

<a id="category-3dadc0e84"></a>

## SM70 复合谓词与特化条件

- [SM70 mma 复合门禁](sm70-mma-conditional-types.md)　`DefaultMmaCore … Wmma`

- [SM70 primitives 复合门禁](sm70-primitives-conditional-types.md)　`Detail … RegularTileIterator`

<a id="category-63765599e"></a>

## SM72 复合谓词与特化条件

- [SM72 mma 复合门禁](sm72-mma-conditional-types.md)　`Wmma`

<a id="category-b89217534"></a>

## SM75 复合谓词与特化条件

- [SM75 mma 复合门禁](sm75-mma-conditional-types.md)　`DefaultMmaCore … Wmma`

<a id="category-d6ede8d8e"></a>

## SM80 复合谓词与特化条件

- [SM80 primitives 复合门禁](sm80-primitives-conditional-types.md)　`::copy_pred`

<a id="category-767a0c528"></a>

## SM90 复合谓词与特化条件

- [SM90 collective 复合门禁（1）](sm90-collective-conditional-types-1.md)　`sm90_gmma_builder`

- [SM90 collective 复合门禁（2）](sm90-collective-conditional-types-2.md)　`sm90_gmma_builder … sm90_mma_tma_gmma_rs_warpspecialized_mixed_input`

- [SM90 collective 复合门禁（3）](sm90-collective-conditional-types-3.md)　`sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input … UniversalTranspositionOperandB::operator()`

- [SM90 copy 复合门禁](sm90-copy-conditional-types.md)　`Copy_Traits〈SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_〉::get_tma_t … Copy_Traits〈SM90_TMA_STORE, NumBitsPerTMA, AuxParams_〉::get_tma_`

- [SM90 epilogue 复合门禁](sm90-epilogue-conditional-types.md)　`sm90_epilogue_tma_warpspecialized … Sm90TmaBuilderImpl`

- [SM90 gemm 复合门禁](sm90-gemm-conditional-types.md)　`sm90_gemm_array_tma_warpspecialized_pingpong … MakeTensor〈SM90::GMMA::sparse_smem_desc〈MajorMode〉〉::operator()`

- [SM90 mma 复合门禁](sm90-mma-conditional-types.md)　`CollectiveMainloopBwdSm90 … MakeTensor〈SM90::GMMA::sparse_smem_desc〈MajorMode〉〉::operator()`

- [SM90 primitives 复合门禁](sm90-primitives-conditional-types.md)　`::kernel_mha`

<a id="category-077de0d4e"></a>

## BLACKWELL 编译断言与可接受的形状

- [BLACKWELL attention · pipeline_mla 等模板](blackwell-attention-compile-constraints.md)　`pipeline_mla · PipelineTmaAsyncMla`

- [BLACKWELL collective · fmha_common 等模板](blackwell-collective-compile-constraints.md)　`fmha_common · ::gemm_reset_zero_acc`

- [BLACKWELL gemm · 81_blackwell_grouped_gemm_blockwise 等模板](blackwell-gemm-compile-constraints.md)　`81_blackwell_grouped_gemm_blockwise · if defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`

- [BLACKWELL pipeline · pipeline 等模板](blackwell-pipeline-compile-constraints.md)　`pipeline · PipelineTmaMultiConsumersAsync::impl_`

- [BLACKWELL primitives · common 等模板](blackwell-primitives-compile-constraints.md)　`TD 必须满足寄存器存储条件 … cosize_v〈decltype(sV_paged_layout)〉 必须等于 cosize_v〈decltype(sV_`

<a id="category-12878772f"></a>

## HOPPER 编译断言与可接受的形状

- [HOPPER attention · 51_hopper_gett 等模板（1）](hopper-attention-compile-constraints-1.md)　`51_hopper_gett · ::main`

- [HOPPER attention · rotary 等模板（2）](hopper-attention-compile-constraints-2.md)　`tQcQ 的 mode 1 长度 必须等于 tRrSinCont 的 mode 1 长度 … S 的 mode 0 长度 必须等于 D 的 mode 0 长度`

- [HOPPER attention · utils 等模板（3）](hopper-attention-compile-constraints-3.md)　`S 的 mode 1 长度 必须等于 D 的 mode 1 长度 … typename Fragment::value_type 的字节数 必须等于 1`

- [HOPPER collective · builder 等模板](hopper-collective-compile-constraints.md)　`builder · CollectiveBuilder`

- [HOPPER epilogue · epilogue 等模板](hopper-epilogue-compile-constraints.md)　`epilogue · CollectiveEpilogue`

- [HOPPER gemm · 51_hopper_gett 等模板](hopper-gemm-compile-constraints.md)　`51_hopper_gett · ::main`

- [HOPPER mma · mainloop_mma 等模板](hopper-mma-compile-constraints.md)　`mainloop_mma · ::mma_f16`

- [HOPPER primitives · 51_hopper_gett 等模板](hopper-primitives-compile-constraints.md)　`51_hopper_gett · ::main`

<a id="category-c717e5447"></a>

## PORTABLE 编译断言与可接受的形状

- [PORTABLE attention · 91_fp4_gemv 等模板（1）](portable-attention-compile-constraints-1.md)　`kVectorSize 必须等于 ThreadShape::kM … 当 条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (O`

- [PORTABLE attention · cuda_types 等模板（2）](portable-attention-compile-constraints-2.md)　`I 必须小于 3 … R〈a,b〉::num 必须大于 0`

- [PORTABLE attention · integral_ratio 等模板（3）](portable-attention-compile-constraints-3.md)　`d 必须不同于 0 … int(result) 必须等于 6`

- [PORTABLE attention · math 等模板（4）](portable-attention-compile-constraints-4.md)　`int(six) 必须等于 6 … ThreadMap::kElementsPerAccess 可被 AccessType::kElements 整除`

- [PORTABLE attention · predicated_tile_access_iterator_residual_last 等模板（5）](portable-attention-compile-constraints-5.md)　`ThreadMap::kElementsPerAccess 可被 AccessType::kElements 整除 … S 的秩 必须等于 Int〈3〉{}`

- [PORTABLE attention · rotary 等模板（6）](portable-attention-compile-constraints-6.md)　`Cos 的 mode 0 长度 必须等于 Sin 的 mode 0 长度 … cute::tuple_element_t〈0、tuple_type〉, int 必须满足“类型相同”`

- [PORTABLE attention · tuple 等模板（7）](portable-attention-compile-constraints-7.md)　`cute::tuple_element_t〈0、tuple_type〉, int 必须满足“类型相同” … InstructionCount::kRow * kTilesPerInstruction 必须等于 4`

- [PORTABLE attention · workspace 等模板（8）](portable-attention-compile-constraints-8.md)　`workspace · ::fill_workspace`

- [PORTABLE collective · collective 等模板（1）](portable-collective-compile-constraints-1.md)　`collective · deduce_mixed_width_dtype`

- [PORTABLE collective · mixed_input_utils 等模板（2）](portable-collective-compile-constraints-2.md)　`mixed_input_utils · LayoutAwareConvertImpl`

- [PORTABLE collective · mixed_input_utils 等模板（3）](portable-collective-compile-constraints-3.md)　`cosize_v〈LayoutIn〉 必须等于 cosize_v〈LayoutOut〉 … size_v〈LayoutOut〉 必须等于 cosize_v〈LayoutOut〉`

- [PORTABLE collective · mixed_input_utils 等模板（4）](portable-collective-compile-constraints-4.md)　`mixed_input_utils · MixedInputUtils::elements_per_smem_scale`

- [PORTABLE collective · sm1xx_common 等模板（5）](portable-collective-compile-constraints-5.md)　`sm1xx_common · ::check_input_datatypes`

- [PORTABLE conv · accessor.conversion.pass 等模板（1）](portable-conv-compile-constraints-1.md)　`decltype(wrapper_acc1)、WrapperA 必须满足“类型相同” … 当 编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ 〉= 800) 生效时，Re`

- [PORTABLE conv · numeric_conversion 等模板（2）](portable-conv-compile-constraints-2.md)　`numeric_conversion · NumericArrayConverter〈cutlass::bfloat16_t, cutlass::uint4b_t, N, Round〉::`

- [PORTABLE conv · numeric_conversion 等模板（3）](portable-conv-compile-constraints-3.md)　`remainder == (total_elements 可被 ParentWidth 整除 … 当 编译分支 __cpp_lib_string_view 〉= 201606L 生效时，typename HostSV::v`

- [PORTABLE copy · assign.copy.pass 等模板（1）](portable-copy-compile-constraints-1.md)　`__compressed_box_choose〈T〉() 必须等于 __compressed_box_specializat … cuda::std::is_trivially_copy_constructible_v〈C〉 必须等于 cuda::std`

- [PORTABLE copy · copy_atom 等模板（2）](portable-copy-compile-constraints-2.md)　`DLayout::rank 必须等于 1 … 当 编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__`

- [PORTABLE copy · reduce_copy__funcs 等模板（3）](portable-copy-compile-constraints-3.md)　`reduce_copy__funcs · ::ncclLsaReduceSumCopy`

- [PORTABLE cub · agent_batch_memcpy 等模板（1）](portable-cub-compile-constraints-1.md)　`TLEV_BUFFERS_PER_THREAD 最小为 BUFFERS_PER_THREAD … 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载`

- [PORTABLE cub · test_param_fail 等模板（2）](portable-cub-compile-constraints-2.md)　`test_param_fail · ::main`

- [PORTABLE epilogue · callbacks 等模板（1）](portable-epilogue-compile-constraints-1.md)　`callbacks · FusionCallbacks`

- [PORTABLE epilogue · dispatch_policy 等模板（2）](portable-epilogue-compile-constraints-2.md)　`StagesC 最小为 1 … BlockShapeMNK 必须满足编译期静态形状或布局条件`

- [PORTABLE epilogue · epilogue_tensor_broadcast 等模板（3）](portable-epilogue-compile-constraints-3.md)　`FrgLayout 必须满足编译期静态形状或布局条件 … extent_row_ 的字节数 必须等于 4`

- [PORTABLE epilogue · predicated_tile_iterator 等模板（4）](portable-epilogue-compile-constraints-4.md)　`extent_row_ 的字节数 必须等于 4 … thread_start_row_ 的字节数 必须等于 4`

- [PORTABLE epilogue · predicated_tile_iterator_strided_dgrad 等模板（5）](portable-epilogue-compile-constraints-5.md)　`thread_start_row_ 的字节数 必须等于 4 … 以下任选一项：（StrideMNL、Stride〈_0,_0, _0〉 必须满足“类型相同”）；（StrideMNL、`

- [PORTABLE gemm · 91_fp4_gemv 等模板（1）](portable-gemm-compile-constraints-1.md)　`kVectorSize 必须等于 ThreadShape::kM … A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言`

- [PORTABLE gemm · blockwise_scale_layout 等模板（2）](portable-gemm-compile-constraints-2.md)　`CtaShape_MNK 必须满足编译期静态形状或布局条件 … typename SrcEngine::value_type、typename DstEngine::value_type`

- [PORTABLE gemm · cooperative_copy 等模板（3）](portable-gemm-compile-constraints-3.md)　`typename SrcEngine::value_type、typename DstEngine::value_type … gmem_a_layout 的 mode 1 长度 必须等于 gmem_b_layout 的 mode 1 长度`

- [PORTABLE gemm · cooperative_gemm_common 等模板（4）](portable-gemm-compile-constraints-4.md)　`smem_a_layout 的 mode 1 长度 必须等于 smem_b_layout 的 mode 1 长度 … stensor 的秩 最小为 rank(Tiler_MN{})`

- [PORTABLE gemm · copy_atom 等模板（5）](portable-gemm-compile-constraints-5.md)　`size〈0〉(ValLayoutDst{}) 必须等于 size(ThrID{}) … 以下任选一项：（ThreadShape::kK 必须等于 1）；（ThreadShape::kK 必须等于 2）；`

- [PORTABLE gemm · default_gemv_core 等模板（6）](portable-gemm-compile-constraints-6.md)　`default_gemv_core · DefaultGemvCore`

- [PORTABLE gemm · depthwise_fprop_pipelined 等模板（7）](portable-gemm-compile-constraints-7.md)　`Base::kStages 必须等于 2 … 同时满足：（TP 必须满足编译期静态形状或布局条件）；（TP 必须满足整型条件）；（rank(TP{}) 必须等于`

- [PORTABLE gemm · dist_gemm_base_schedule 等模板（8）](portable-gemm-compile-constraints-8.md)　`dist_gemm_base_schedule · BaseSchedule`

- [PORTABLE gemm · float_subbyte 等模板（9）](portable-gemm-compile-constraints-9.md)　`float_subbyte · mx_float6_t`

- [PORTABLE gemm · gemm 等模板（10）](portable-gemm-compile-constraints-10.md)　`A 的 mode 1 长度 必须等于 C 的 mode 1 长度 … LayoutC_、layout::RowMajor 必须满足“类型相同”`

- [PORTABLE gemm · gemm_sparse_universal_with_absmax 等模板（11）](portable-gemm-compile-constraints-11.md)　`LayoutC_、layout::RowMajor 必须满足“类型相同” … InternalStrideC 必须满足行或列主序条件`

- [PORTABLE gemm · gemm_testbed_3x_ptr_array 等模板（12）](portable-gemm-compile-constraints-12.md)　`InternalStrideC 必须满足行或列主序条件 … 当 条件分支 (allocate_device_tensors) 生效时，void* 的字节数 必须等于 8`

- [PORTABLE gemm · grouped_gemm_operation_profiler 等模板（13）](portable-gemm-compile-constraints-13.md)　`grouped_gemm_operation_profiler · ::GroupedGemmOperationProfiler::initialize_workspace`

- [PORTABLE gemm · kernel_backward 等模板（14）](portable-gemm-compile-constraints-14.md)　`kBlockSizeJ 可被 kParallelKeys 整除 … Element、float 必须满足“类型相同”`

- [PORTABLE gemm · mma_accum_lambda_iterator 等模板（15）](portable-gemm-compile-constraints-15.md)　`Element、float 必须满足“类型相同” … 同时满足：（Shape::kM 可被 ArchMmaOperator::Shape::kM 整除）；（Shape::kN`

- [PORTABLE gemm · mma_complex_tensor_op 等模板（16）](portable-gemm-compile-constraints-16.md)　`mma_complex_tensor_op · MmaComplexTensorOp`

- [PORTABLE gemm · mma_simt_tile_iterator 等模板（17）](portable-gemm-compile-constraints-17.md)　`Shape::kColumn 必须大于 0 … Shape::kRow 必须大于 0`

- [PORTABLE gemm · mma_simt_tile_iterator 等模板（18）](portable-gemm-compile-constraints-18.md)　`mma_simt_tile_iterator · MmaSimtTileIterator〈Shape_, Operand::kC, Element_, layout::RowMajor,`

- [PORTABLE gemm · mma_tensor_op_tile_iterator 等模板（19）](portable-gemm-compile-constraints-19.md)　`Shape::kContiguous 可被 kLdsmOpOuter 整除 … 以下任选一项：（ElementA、cutlass::half_t 必须满足“类型相同”）；（ElementA、cut`

- [PORTABLE gemm · mma_with_reduction_tensor_op 等模板（20）](portable-gemm-compile-constraints-20.md)　`mma_with_reduction_tensor_op · MmaWithReductionTensorOp`

- [PORTABLE gemm · numeric_conversion 等模板（21）](portable-gemm-compile-constraints-21.md)　`numeric_conversion · NumericArrayConverterPacked4Element`

- [PORTABLE gemm · predicated_tile_access_iterator_residual_last 等模板（22）](portable-gemm-compile-constraints-22.md)　`predicated_tile_access_iterator_residual_last · ::CUTLASS_HOST_DEVICE PredicatedTileAccessIter`

- [PORTABLE gemm · reverse 等模板（23）](portable-gemm-compile-constraints-23.md)　`decltype(t_r)、reverse_type 必须满足“类型相同” … A 的消费分片的 mode 1 长度 必须等于 B 的消费分片的 mode 1 长度`

- [PORTABLE gemm · sgemm_1 等模板（24）](portable-gemm-compile-constraints-24.md)　`cta_tiler 的 mode 2 长度 % tA 的 mode 1 长度 必须等于 Int〈0〉{} … 当 条件分支 (is_tuple〈Coord〉::value && is_tuple〈SShape〉::value && is_`

- [PORTABLE gemm · stride 等模板（25）](portable-gemm-compile-constraints-25.md)　`stride · ::crd2crd`

- [PORTABLE gemm · tile_scheduler 等模板（26）](portable-gemm-compile-constraints-26.md)　`tile_scheduler · TileSchedulerSelector`

- [PORTABLE gemm · tuple_algorithms 等模板（27）](portable-gemm-compile-constraints-27.md)　`tuple_algorithms · ::append`

- [PORTABLE mma · b2b_mma_multistage 等模板（1）](portable-mma-compile-constraints-1.md)　`Base::kWarpGemmIterations0 必须大于 1 … 同时满足：（kPadK 最小为 0）；（kPadK 可被 8 整除）`

- [PORTABLE mma · flash_attn_mma_share_kv_swizzle_q 等模板（2）](portable-mma-compile-constraints-2.md)　`flash_attn_mma_share_kv_swizzle_q · ::flash_attn_mma_stages_split_q_shared_kv_swizzle_q_kernel`

- [PORTABLE mma · flash_attn_mma_share_qkv_F32F16F16F32_rr 等模板（3）](portable-mma-compile-constraints-3.md)　`kHeadDim 最小为 32 … 以下任选一项：（kStep 必须等于 4）；（kStep 必须等于 8）`

- [PORTABLE mma · flash_attn_mma_split_kv 等模板（4）](portable-mma-compile-constraints-4.md)　`flash_attn_mma_split_kv · ::flash_attn_mma_stages_split_kv_kernel`

- [PORTABLE mma · flash_attn_mma_tiling_qk_swizzle_qk 等模板（5）](portable-mma-compile-constraints-5.md)　`kWarpTileSeqLenP 必须等于 1 … kWarpTileSeqLenQ 必须等于 1`

- [PORTABLE mma · flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32 等模板（6）](portable-mma-compile-constraints-6.md)　`kWarpTileSeqLenQ 必须等于 1 … DLayout::rank 必须等于 1`

- [PORTABLE mma · mma_atom 等模板（7）](portable-mma-compile-constraints-7.md)　`atensor 的秩 最小为 Int〈3〉{} … 当 编译分支 __cccl_ptx_isa 〉= 880 生效时，以下任选一项：（__kind 必须等于 kind_mx`

- [PORTABLE mma · tcgen05_mma 等模板（8）](portable-mma-compile-constraints-8.md)　`tcgen05_mma · ::tcgen05_mma_block_scale_block32_tmem_a_collector_a_fill`

- [PORTABLE mma · tcgen05_mma_ws 等模板（9）](portable-mma-compile-constraints-9.md)　`tcgen05_mma_ws · ::tcgen05_mma_ws_tmem_a_collector_b3_discard`

- [PORTABLE nccl · all_gather 等模板（1）](portable-nccl-compile-constraints-1.md)　`all_gather · RunWorkColl〈ncclFuncAllGather, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIM`

- [PORTABLE nccl · proxy 等模板（2）](portable-nccl-compile-constraints-2.md)　`2*NCCL_MAX_DEV_WORK_P2P_PER_BATCH 最大为 MAXCHANNELS … 当 编译分支 NCCL_CHECK_CUDACC 生效时，(n & (n - 1)) 必须等于 0`

- [PORTABLE pipeline · pipeline_tma_async_warp_specialized 等模板](portable-pipeline-compile-constraints.md)　`pipeline_tma_async_warp_specialized · ::384, 1) __global__ static void`

- [PORTABLE primitives · 91_fp4_gemv 等模板（1）](portable-primitives-compile-constraints-1.md)　`kVectorSize 必须等于 ThreadShape::kM … static_traits.global_l1_cache_supported 必须等于 dynamic_traits.gl`

- [PORTABLE primitives · arch_traits.c2h 等模板（2）](portable-primitives-compile-constraints-2.md)　`static_traits.gpu_overlap 必须等于 dynamic_traits.gpu_overlap … 当 编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支，编译分支 __CUDA_ARCH__ 〉= 900`

- [PORTABLE primitives · barriers 等模板（3）](portable-primitives-compile-constraints-3.md)　`barriers · MBarrier::mha::conditional_t〈scope == Scope::CTA, ArrivalToken, void〉 arrive`

- [PORTABLE primitives · compute_capability.pass 等模板（4）](portable-primitives-compile-constraints-4.md)　`noexcept(operator 最大为 (cuda::compute_capability{}, cuda::compu … const IntType&、int 必须满足“可转换到后者”`

- [PORTABLE primitives · ctor.dh_array.pass 等模板（5）](portable-primitives-compile-constraints-5.md)　`const IntType&、int 必须满足“可转换到后者” … cuda::std::is_default_constructible〈checked_accessor〈T〉〉::value`

- [PORTABLE primitives · ctor.dh_map_acc.pass 等模板（6）](portable-primitives-compile-constraints-6.md)　`cuda::std::is_default_constructible〈typename checked_accessor〈T〉 … 当 条件分支 (::std::is_same_v〈T, cublasStatus_t〉)，前项的 else 分支，条件分支 (:`

- [PORTABLE primitives · cuda_safe_call 等模板（7）](portable-primitives-compile-constraints-7.md)　`cuda_safe_call · cuda_exception::cuda_exception`

- [PORTABLE primitives · determine_arg_t.compile.pass 等模板（8）](portable-primitives-compile-constraints-8.md)　`__fmt_determine_arg_t〈Context, cuda::std::basic_string_view〈Char … Rank 必须大于 0`

- [PORTABLE primitives · fast_math 等模板（9）](portable-primitives-compile-constraints-9.md)　`Rank 必须大于 0 … typename HQR::value_type、T 必须满足“类型相同”`

- [PORTABLE primitives · hierarchy_query_signatures.compile.pass 等模板（10）](portable-primitives-compile-constraints-10.md)　`T、decltype(cuda::block_level::count_as〈T〉(level, hier)) 必须满足“ … Bitpatterns 必须等于 0`

- [PORTABLE primitives · host_launch_scope 等模板（11）](portable-primitives-compile-constraints-11.md)　`host_launch_scope · host_launch_scope::operator-〉*`

- [PORTABLE primitives · kernel_checkpointing_ssu_common 等模板（12）](portable-primitives-compile-constraints-12.md)　`kernel_checkpointing_ssu_common · ::load_tile_async`

- [PORTABLE primitives · layout 等模板（13）](portable-primitives-compile-constraints-13.md)　`layout · ::upcast`

- [PORTABLE primitives · mha 等模板（14）](portable-primitives-compile-constraints-14.md)　`mha · ::smemQKPartGemm`

- [PORTABLE primitives · mixed_dtype_utils 等模板（15）](portable-primitives-compile-constraints-15.md)　`sizeof_bits_v〈ElementScale〉 必须等于 8 … StrideIntT 必须满足整型条件`

- [PORTABLE primitives · packed_stride 等模板（16）](portable-primitives-compile-constraints-16.md)　`IntT 必须满足整型条件 … (kRegPipeKV & kPersistVs2r) 必须等于 0`

- [PORTABLE primitives · prefill 等模板（17）](portable-primitives-compile-constraints-17.md)　`prefill · ::check_small_d_compiling_states`

- [PORTABLE primitives · properties.pass 等模板（18）](portable-primitives-compile-constraints-18.md)　`decltype(m.is_exhaustive())、bool 必须满足“类型相同” … 当 编译分支 __CUDAX_EXECUTION_STREAM_SCHEDULER 生效时，__block_threads`

- [PORTABLE primitives · segmented_sort 等模板（19）](portable-primitives-compile-constraints-19.md)　`OffsetT 的字节数 必须等于 cuda::std::int64_t 的字节数 … sizeof_bits〈Element〉::value 最大为 sizeof_bits〈Storage〉::value`

- [PORTABLE primitives · subbyte_reference 等模板（20）](portable-primitives-compile-constraints-20.md)　`sizeof_bits〈Element〉::value 最大为 sizeof_bits〈StorageVec〉::value … 当 编译分支 TEST_CUDA_COMPILER(NVCC) &#124;&#124; TEST_CUDA_COMPILER(`

- [PORTABLE primitives · test_platform.pass 等模板（21）](portable-primitives-compile-constraints-21.md)　`test_platform.pass · ::test`

- [PORTABLE primitives · trtllm_fused_moe_routing_custom 等模板（22）](portable-primitives-compile-constraints-22.md)　`MaxNumExperts 可被 NumThreadsExperts 整除 … ::cuda::std::__type_copy_if〈::cuda::std::__type_list〈char[1]、c`

- [PORTABLE primitives · type_list.pass 等模板（23）](portable-primitives-compile-constraints-23.md)　`::cuda::std::__type_fold_left〈 ::cuda::std::__type_list〈 Int〈0〉 … typename MDS::extents_type、E 必须满足“类型相同”`

- [PORTABLE primitives · types.pass 等模板（24）](portable-primitives-compile-constraints-24.md)　`typename MDS::extents_type、E 必须满足“类型相同” … 当 编译分支 VEC_DTYPES_CUH_ 生效时，vec_size 可被 8 整除`

- [PORTABLE primitives · vec_dtypes 等模板（25）](portable-primitives-compile-constraints-25.md)　`vec_dtypes · vec_t〈uint8_t, vec_size〉`

- [PORTABLE ptx · clusterlaunchcontrol 等模板（1）](portable-ptx-compile-constraints-1.md)　`clusterlaunchcontrol · ::clusterlaunchcontrol_query_cancel_get_first_ctaid`

- [PORTABLE ptx · ld 等模板（2）](portable-ptx-compile-constraints-2.md)　`ld · ::ld_L2_256B`

- [PORTABLE ptx · mbarrier_test_wait 等模板（3）](portable-ptx-compile-constraints-3.md)　`mbarrier_test_wait · ::mbarrier_test_wait`

- [PORTABLE ptx · prmt 等模板（4）](portable-ptx-compile-constraints-4.md)　`prmt · ::::cuda::std::uint32_t prmt`

- [PORTABLE ptx · tcgen05_ld 等模板（5）](portable-ptx-compile-constraints-5.md)　`tcgen05_ld · ::::cuda::std::int32_t tcgen05_ld_red_32x32b`

- [PORTABLE ptx · tcgen05_ld 等模板（6）](portable-ptx-compile-constraints-6.md)　`tcgen05_ld · ::tcgen05_ld_red_32x32b`

- [PORTABLE reduce · agent_reduce 等模板](portable-reduce-compile-constraints.md)　`(BLOCK_THREADS % WARP_THREADS) 必须等于 0 … T 的字节数 最大为 unsigned 的字节数`

- [PORTABLE thrust · complex 等模板](portable-thrust-compile-constraints.md)　`alignof(thrust::complex〈T const〉) 必须等于 alignof(VectorT) … thrust::random::detail::log2(9u) 必须等于 3u`

<a id="category-6d2fbf8d6"></a>

## SM100 编译断言与可接受的形状

- [SM100 attention · sm100_fmha_bwd_kernel_tma_warpspecialized 等模板（1）](sm100-attention-compile-constraints-1.md)　`SharedStorageSize 最大为 cutlass::arch::sm100_smem_capacity_bytes … static_cast〈int〉(TmemAllocation::kTotal) 最大为 TmemAllocator::Sm`

- [SM100 attention · sm100_fmha_mla_tma_warpspecialized 等模板（2）](sm100-attention-compile-constraints-2.md)　`static_cast〈int〉(TmemAllocation::kTotal) 最大为 TmemAllocator::Sm … 以下任选一项：（InitMasks、cute::true_type 必须满足“类型相同”）；（InitMasks、c`

- [SM100 collective · fmha_common 等模板（1）](sm100-collective-compile-constraints-1.md)　`fmha_common · ::gemm_reset_zero_acc`

- [SM100 collective · sm100_blockscaled_mma_array_warpspecialized_rcggemm 等模板（2）](sm100-collective-compile-constraints-2.md)　`FrgEngine 必须满足Tensor Memory条件 … remove_cvref_t〈decltype(get〈1〉(ElementPairA{}))〉、remove_cvref_`

- [SM100 collective · sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized 等模板（3）](sm100-collective-compile-constraints-3.md)　`remove_cvref_t〈decltype(get〈1〉(ElementPairA{}))〉、remove_cvref_ … 以下任选一项：（shape〈1〉(CtaShape_MNK{}) 必须等于 192）；（shape〈1〉(CtaShap`

- [SM100 collective · sm100_blockscaled_mma_warpspecialized 等模板（4）](sm100-collective-compile-constraints-4.md)　`sm100_blockscaled_mma_warpspecialized · CollectiveMma`

- [SM100 collective · sm100_blockscaled_sparse_mma_warpspecialized 等模板（5）](sm100-collective-compile-constraints-5.md)　`shape〈2〉(CtaShape_MNK{}) % SfAtomK{} 必须等于 0 … size〈1〉(CtaTileShape_MNK{}) 最小为 ScaleGranularityN`

- [SM100 collective · sm100_blockwise_umma_builder 等模板（6）](sm100-collective-compile-constraints-6.md)　`size〈1〉(CtaTileShape_MNK{}) 最小为 ScaleGranularityN … 同时满足：（N 可被 8 整除）；（N 最大为 256）`

- [SM100 collective · sm100_common 等模板（7）](sm100-collective-compile-constraints-7.md)　`sm100_common · ::sm100_make_1sm_ts_trivial_tiled_mma`

- [SM100 collective · sm100_common 等模板（8）](sm100-collective-compile-constraints-8.md)　`sm100_common · ::sm100_make_trivial_mixed_input_tiled_mma`

- [SM100 collective · sm100_fmha_gen_mainloop_warpspecialized 等模板（9）](sm100-collective-compile-constraints-9.md)　`shape(tTMEM_STOREcO) 必须等于 shape(tTMEM_LOADcO) … rank(SmemLayoutAtomB{}) 必须等于 2`

- [SM100 collective · sm100_interleaved_complex_umma_builder 等模板（10）](sm100-collective-compile-constraints-10.md)　`PipelineStages 最小为 2 … rank(SmemLayoutAtomB{}) 必须等于 2`

- [SM100 collective · sm100_mma_array_warpspecialized 等模板（11）](sm100-collective-compile-constraints-11.md)　`rank(SmemLayoutAtomB{}) 必须等于 2 … size〈1, 0〉(InternalLayoutSFA{}) 必须等于 size〈1, 0〉(InternalLayout`

- [SM100 collective · sm100_mma_array_warpspecialized_blockwise_scaling 等模板（12）](sm100-collective-compile-constraints-12.md)　`size〈1〉(CtaShape_MNK{}) 最小为 ScaleGranularityN … ((size〈0,0〉(CtaShapeB_NK{}) * size〈1〉(CtaShapeB_NK{})) % size〈0〉`

- [SM100 collective · sm100_mma_array_warpspecialized_interleaved_complex_emulated 等模板（13）](sm100-collective-compile-constraints-13.md)　`((size〈0,1〉(CtaShapeA_MK{}) * size〈2〉(CtaShapeA_MK{})) % size〈1〉 … 同时满足：（cute::UMMA::DescriptorIterator、typename TiledMma::FrgTyp`

- [SM100 collective · sm100_mma_array_warpspecialized_rcggemm 等模板（14）](sm100-collective-compile-constraints-14.md)　`sm100_mma_array_warpspecialized_rcggemm · CollectiveMma`

- [SM100 collective · sm100_mma_mixed_tma_cpasync_warpspecialized 等模板（15）](sm100-collective-compile-constraints-15.md)　`((size〈0,1〉(MmaShapeB_NK{}) * size〈2〉(MmaShapeB_NK{})) % size〈1〉 … rank(FrgLayout{}) 必须等于 3`

- [SM100 collective · sm100_mma_warpspecialized 等模板（16）](sm100-collective-compile-constraints-16.md)　`rank(FrgLayout{}) 必须等于 3 … size〈1〉(EpilogueTile{}) 最大为 size〈1〉(CtaShape_MNK{})`

- [SM100 collective · sm100_mma_warpspecialized_blockwise_scaling 等模板（17）](sm100-collective-compile-constraints-17.md)　`size〈1〉(EpilogueTile{}) 最大为 size〈1〉(CtaShape_MNK{}) … ElementA、float 必须满足“类型相同”`

- [SM100 collective · sm100_mma_warpspecialized_emulated 等模板（18）](sm100-collective-compile-constraints-18.md)　`ElementA、float 必须满足“类型相同” … 当 条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前`

- [SM100 collective · sm100_mma_warpspecialized_mixed_input 等模板（19）](sm100-collective-compile-constraints-19.md)　`sm100_mma_warpspecialized_mixed_input · ::to_underlying_arguments`

- [SM100 collective · sm100_mma_warpspecialized_planar_complex 等模板（20）](sm100-collective-compile-constraints-20.md)　`rank(SmemLayoutAtomA{}) 必须等于 2 … 当 条件分支 (cute::is_same_v〈ElementAMmaRaw, cutlass::tfloat32_t〉) 生`

- [SM100 collective · sm100_sparse_umma_builder 等模板（21）](sm100-collective-compile-constraints-21.md)　`sm100_sparse_umma_builder · ::sm100_make_sparse_1sm_trivial_tiled_mma`

- [SM100 copy · copy_traits_sm100 等模板](sm100-copy-compile-constraints.md)　`coalesce(layout(dst)) 必须等于 coalesce(upcast〈sizeof_bits〈DstType … size(idx) 必须等于 4`

- [SM100 epilogue · sm100_builder 等模板（1）](sm100-epilogue-compile-constraints-1.md)　`sm100_builder · ::epilogue_tile`

- [SM100 epilogue · sm100_epilogue_array_nosmem 等模板（2）](sm100-epilogue-compile-constraints-2.md)　`sizeof_bits_v〈ElementD〉 必须不同于 6 … ! (ReuseTmem && AccumulatorPipeline::Stages 必须不同于 1)`

- [SM100 epilogue · sm100_epilogue_array_tma_warpspecialized 等模板（3）](sm100-epilogue-compile-constraints-3.md)　`! (ReuseTmem && AccumulatorPipeline::Stages 必须不同于 1) … rank(ProblemShapeMNKL{}) 必须等于 4`

- [SM100 epilogue · sm100_epilogue_nosmem 等模板（4）](sm100-epilogue-compile-constraints-4.md)　`rank(ProblemShapeMNKL{}) 必须等于 4 … FragmentSize 可被 SFVecSize 整除`

- [SM100 gemm · copy_traits_sm100 等模板（1）](sm100-gemm-compile-constraints-1.md)　`coalesce(layout(dst)) 必须等于 coalesce(upcast〈sizeof_bits〈DstType … 以下任选一项：（N 必须等于 64）；（N 必须等于 128）；（N 必须等于 256）`

- [SM100 gemm · gemm 等模板（2）](sm100-gemm-compile-constraints-2.md)　`gemm · SM100_MMA_F16BF16_WS_TS_NOELECT`

- [SM100 gemm · mma_sm100_umma 等模板（3）](sm100-gemm-compile-constraints-3.md)　`M 必须等于 128 … TB 必须满足寄存器存储条件`

- [SM100 gemm · mma_traits_sm100 等模板（4）](sm100-gemm-compile-constraints-4.md)　`TB 必须满足寄存器存储条件 … TC 必须满足Tensor Memory条件`

- [SM100 gemm · mma_traits_sm100 等模板（5）](sm100-gemm-compile-constraints-5.md)　`TC 必须满足Tensor Memory条件 … 同时满足：（sizeof_bits_v〈a_type〉 必须等于 4）；（sizeof_bits_v〈b_type〉`

- [SM100 gemm · mma_traits_sm100 等模板（6）](sm100-gemm-compile-constraints-6.md)　`TA 必须满足寄存器存储条件 … TA 必须满足Tensor Memory条件`

- [SM100 gemm · mma_traits_sm100 等模板（7）](sm100-gemm-compile-constraints-7.md)　`TA 必须满足Tensor Memory条件 … TileShapeH{} 必须等于 128`

- [SM100 gemm · sm100_fmha_mla_tma_warpspecialized 等模板（8）](sm100-gemm-compile-constraints-8.md)　`TileShapeL{} % TileShapeR{} 必须等于 0 … 以下任选一项：（rank(ProblemShapeGemm{}) 必须等于 3）；（rank(ProblemShapeG`

- [SM100 gemm · sm100_gemm_mixed_tma_cpasync_warpspecialized 等模板（9）](sm100-gemm-compile-constraints-9.md)　`sm100_gemm_mixed_tma_cpasync_warpspecialized · GemmUniversal`

- [SM100 gemm · sm100_pipeline 等模板（10）](sm100-gemm-compile-constraints-10.md)　`sm100_pipeline · PipelineUmmaAsync::producer_try_acquire`

- [SM100 mma · mma_sm100_desc 等模板（1）](sm100-mma-compile-constraints-1.md)　`mma_sm100_desc · ::F16F32Format to_F16F32Format`

- [SM100 mma · mma_sm100_umma 等模板（2）](sm100-mma-compile-constraints-2.md)　`a_major 必须等于 UMMA::Major::K … 同时满足：（N 可被 8 整除）；（8 最大为 N）；（N 最大为 256）`

- [SM100 mma · mma_sm100_umma 等模板（3）](sm100-mma-compile-constraints-3.md)　`mma_sm100_umma · SM100_MMA_MXF8F6F4_SS`

- [SM100 mma · mma_sm100_umma 等模板（4）](sm100-mma-compile-constraints-4.md)　`a_major 必须等于 UMMA::Major::K … 当 条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMod`

- [SM100 mma · mma_traits_sm100 等模板（5）](sm100-mma-compile-constraints-5.md)　`mma_traits_sm100 · ::SmemDescriptor make_umma_desc`

- [SM100 mma · mma_traits_sm100 等模板（6）](sm100-mma-compile-constraints-6.md)　`TB 必须满足寄存器存储条件 … 同时满足：（sizeof_bits_v〈a_type〉 最大为 8）；（sizeof_bits_v〈b_type〉 最`

- [SM100 mma · mma_traits_sm100 等模板（7）](sm100-mma-compile-constraints-7.md)　`mma_traits_sm100 · MMA_Traits`

- [SM100 mma · mma_traits_sm100 等模板（8）](sm100-mma-compile-constraints-8.md)　`TB 必须满足寄存器存储条件 … TC 必须满足Tensor Memory条件`

- [SM100 mma · mma_traits_sm100 等模板（9）](sm100-mma-compile-constraints-9.md)　`TC 必须满足Tensor Memory条件 … 同时满足：（sizeof_bits_v〈ValTypeA〉 最大为 sizeof_bits_v〈uint8_t〉）；（s`

- [SM100 mma · mma_traits_sm100 等模板（10）](sm100-mma-compile-constraints-10.md)　`mma_traits_sm100 · MMA_Traits`

- [SM100 mma · mma_traits_sm100 等模板（11）](sm100-mma-compile-constraints-11.md)　`TB 必须满足寄存器存储条件 … TA 必须满足寄存器存储条件`

- [SM100 mma · mma_traits_sm100 等模板（12）](sm100-mma-compile-constraints-12.md)　`TA 必须满足寄存器存储条件 … 同时满足：（sizeof_bits_v〈a_type〉 必须等于 sizeof_bits_v〈b_type〉）；（siz`

- [SM100 mma · mma_traits_sm100 等模板（13）](sm100-mma-compile-constraints-13.md)　`mma_traits_sm100 · MMA_Traits〈SM100_MMA_S8_TS〈a_type, b_type, c_type, M, N, a_major, b_major,`

- [SM100 mma · mma_traits_sm100 等模板（14）](sm100-mma-compile-constraints-14.md)　`TD 必须满足Tensor Memory条件 … 当 条件分支 (N_SM == 1) 生效时，以下任选一项：（TmemAlloc 必须等于 UMMA::TmemAllo`

- [SM100 mma · mma_traits_sm100 等模板（15）](sm100-mma-compile-constraints-15.md)　`mma_traits_sm100 · tmem_frg::make`

- [SM100 pipeline · pipeline_mla 等模板](sm100-pipeline-compile-constraints.md)　`pipeline_mla · PipelineTmaAsyncMla`

- [SM100 primitives · common_subroutine 等模板](sm100-primitives-compile-constraints.md)　`BARRIER_WARP13_SYNC_ID 必须等于 BARRIER_WARP02_SYNC_ID+1 … CtaShape_MN_K 必须满足编译期静态形状或布局条件`

<a id="category-7b6b79958"></a>

## SM103 编译断言与可接受的形状

- [SM103 collective · sm103_blockscaled_mma_array_warpspecialized 等模板（1）](sm103-collective-compile-constraints-1.md)　`FrgEngine 必须满足Tensor Memory条件 … ElementPairB 必须满足元组类型条件`

- [SM103 collective · sm103_blockscaled_umma_builder 等模板（2）](sm103-collective-compile-constraints-2.md)　`size〈2〉(TileShape_MNK{}) 必须等于 _768{}`

- [SM103 gemm · sm103_blockscaled_gemm_array_tma_warpspecialized 等模板](sm103-gemm-compile-constraints.md)　`SharedStorageSize 最大为 cutlass::arch::sm100_smem_capacity_bytes`

<a id="category-62ce361ee"></a>

## SM120 编译断言与可接受的形状

- [SM120 attention · cute_extension 等模板](sm120-attention-compile-constraints.md)　`sfatensor 的秩 最小为 Int〈2〉{} … kHeadDim 可被 32 整除`

- [SM120 collective · sm120_array_mma_builder 等模板（1）](sm120-collective-compile-constraints-1.md)　`sm120_array_mma_builder · CollectiveBuilder`

- [SM120 collective · sm120_blockscaled_mma_array_tma 等模板（2）](sm120-collective-compile-constraints-2.md)　`remove_cvref_t〈decltype(get〈1〉(ElementPairA{}))〉、remove_cvref_ … B 的共享视图的 mode 2 长度 必须等于 sSFA 的 mode 2 长度`

- [SM120 collective · sm120_blockscaled_mma_tma 等模板（3）](sm120-collective-compile-constraints-3.md)　`B 的共享视图的 mode 2 长度 必须等于 sSFA 的 mode 2 长度 … Int〈DispatchPolicy::StagesB〉{} 必须等于 B 的共享视图的 mode 2 长度`

- [SM120 collective · sm120_blockscaled_sparse_mma_tma 等模板（4）](sm120-collective-compile-constraints-4.md)　`A 的寄存器分片的 mode 1 长度 必须等于 累加器视图的 mode 1 长度 … GmemTiledCopyA、SM90_TMA_LOAD 必须满足“类型相同”`

- [SM120 collective · sm120_blockscaled_sparse_mma_tma 等模板（5）](sm120-collective-compile-constraints-5.md)　`GmemTiledCopyA、SM90_TMA_LOAD 必须满足“类型相同” … A 的寄存器分片的 mode 1 长度 必须等于 累加器视图的 mode 1 长度`

- [SM120 collective · sm120_mma_array_tma_blockwise_scaling 等模板（6）](sm120-collective-compile-constraints-6.md)　`B 的寄存器分片的 mode 1 长度 必须等于 累加器视图的 mode 2 长度 … Int〈DispatchPolicy::Stages〉{} 必须等于 A 的共享视图的 mode 2 长度`

- [SM120 collective · sm120_mma_tma 等模板（7）](sm120-collective-compile-constraints-7.md)　`Int〈DispatchPolicy::Stages〉{} 必须等于 A 的共享视图的 mode 2 长度 … (size〈2〉(TileShape{}) % size〈1〉(SmemLayoutAtomA{})) 必须等于 0`

- [SM120 collective · sm120_mma_tma_blockwise_scaling 等模板（8）](sm120-collective-compile-constraints-8.md)　`(size〈2〉(TileShape{}) % size〈1〉(SmemLayoutAtomA{})) 必须等于 0 … (size〈0〉(TileShape{}) % size〈0〉(SmemLayoutAtomA{})) 必须等于 0`

- [SM120 collective · sm120_sparse_mma_tma 等模板（9）](sm120-collective-compile-constraints-9.md)　`(size〈0〉(TileShape{}) % size〈0〉(SmemLayoutAtomA{})) 必须等于 0 … rank(SmemLayoutB{}) 必须等于 3`

- [SM120 copy · copy 等模板](sm120-copy-compile-constraints.md)　`D 的秩 必须等于 Int〈3〉{} … S 的 mode 2 长度 必须等于 D 的 mode 2 长度`

- [SM120 epilogue · epilogue 等模板](sm120-epilogue-compile-constraints.md)　`D 的秩 必须等于 Int〈3〉{} … visit_results 的 mode 2 长度 可被 AccFragsPerSF 整除`

- [SM120 gemm · gemm_groupwise_sm120 等模板](sm120-gemm-compile-constraints.md)　`gemm_groupwise_sm120 · ::CutlassGroupwiseScaledGEMMSM120`

- [SM120 mma · mma_sm120 等模板](sm120-mma-compile-constraints.md)　`mma_sm120 · SM120_16x8x32_TN`

- [SM120 primitives · builder 等模板](sm120-primitives-compile-constraints.md)　`kNumMathWarps 必须等于 8 … KT::kUseTmaStore 必须为真`

<a id="category-152dc6c17"></a>

## SM60 编译断言与可接受的形状

- [SM60 gemm · mma_sm60 等模板](sm60-gemm-compile-constraints.md)　`Shape::kM 可被 2 整除 … Shape::kN 可被 2 整除`

<a id="category-8ccaedf44"></a>

## SM70 编译断言与可接受的形状

- [SM70 collective · sm70_mma_twostage 等模板（1）](sm70-collective-compile-constraints-1.md)　`rank(SmemLayoutA{}) 必须等于 2 … (size〈0〉(TileShape{}) % size〈0〉(SmemLayoutAtomA{})) 必须等于 0`

- [SM70 collective · sm70_mma_twostage 等模板（2）](sm70-collective-compile-constraints-2.md)　`(size〈0〉(TileShape{}) % size〈0〉(SmemLayoutAtomA{})) 必须等于 0 … rank(SmemLayoutAtomB{}) 必须等于 2`

- [SM70 epilogue · sm70_epilogue_vectorized 等模板](sm70-epilogue-compile-constraints.md)　`rank(BlockCoordMNKL{}) 必须等于 4 … rank(InternalStrideD{}) 必须等于 3`

- [SM70 gemm · default_mma_core_sm70 等模板（1）](sm70-gemm-compile-constraints-1.md)　`default_mma_core_sm70 · DefaultMmaCore`

- [SM70 gemm · sgemm_sm70 等模板（2）](sm70-gemm-compile-constraints-2.md)　`size〈1〉(BSmemLayout{}) 必须等于 cta_tiler 的 mode 2 长度 … rank(typename ProblemShape::UnderlyingProblemShape{}) 必须等于 4`

<a id="category-813dcaf13"></a>

## SM75 编译断言与可接受的形状

- [SM75 copy · copy_sm75 等模板](sm75-copy-compile-constraints.md)　`copy_sm75 · ::copy_ldsm`

- [SM75 gemm · copy_sm75 等模板](sm75-gemm-compile-constraints.md)　`copy_sm75 · ::copy_ldsm`

<a id="category-a9d89cbcc"></a>

## SM80 编译断言与可接受的形状

- [SM80 attention · decode_mla_cute_sm80 等模板](sm80-attention-compile-constraints.md)　`decode_mla_cute_sm80 · ::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`

- [SM80 collective · collective_inverse 等模板（1）](sm80-collective-compile-constraints-1.md)　`a_frag_atom_size 可被 c_frag_atom_size 整除 … Int〈DispatchPolicy::Stages〉{} 必须等于 A 的共享视图的 mode 2 长度`

- [SM80 collective · sm80_mma_multistage 等模板（2）](sm80-collective-compile-constraints-2.md)　`Int〈DispatchPolicy::Stages〉{} 必须等于 A 的共享视图的 mode 2 长度 … A 的寄存器分片的 mode 1 长度 必须等于 累加器视图的 mode 1 长度`

- [SM80 collective · sm80_mma_multistage 等模板（3）](sm80-collective-compile-constraints-3.md)　`A 的寄存器分片的 mode 1 长度 必须等于 累加器视图的 mode 1 长度 … rank(SmemLayoutAtomA{}) 必须等于 2`

- [SM80 collective · sm80_mma_multistage 等模板（4）](sm80-collective-compile-constraints-4.md)　`rank(SmemLayoutAtomA{}) 必须等于 2 … rank(SmemLayoutAtomB{}) 必须等于 2`

- [SM80 copy · copy_sm80 等模板](sm80-copy-compile-constraints.md)　`copy_sm80 · SM80_CP_ASYNC_CACHEALWAYS`

- [SM80 gemm · copy_sm80 等模板（1）](sm80-gemm-compile-constraints-1.md)　`copy_sm80 · SM80_CP_ASYNC_CACHEALWAYS`

- [SM80 gemm · default_mma_core_sm80 等模板（2）](sm80-gemm-compile-constraints-2.md)　`default_mma_core_sm80 · DefaultMmaCore`

- [SM80 gemm · default_multistage_mma_complex_core_sm80 等模板（3）](sm80-gemm-compile-constraints-3.md)　`default_multistage_mma_complex_core_sm80 · DefaultMultistageMmaComplexCore`

- [SM80 gemm · mma_complex_tensor_op_tile_iterator_sm80 等模板（4）](sm80-gemm-compile-constraints-4.md)　`sizeof_bits〈Element_〉::value 必须等于 128 … shape_MNK 的秩 必须等于 Int〈3〉{}`

- [SM80 gemm · sgemm_sm80 等模板（5）](sm80-gemm-compile-constraints-5.md)　`shape_MNK 的秩 必须等于 Int〈3〉{} … tBgB 的 mode 2 长度 必须等于 tBsB 的 mode 2 长度`

- [SM80 primitives · helpers 等模板](sm80-primitives-compile-constraints.md)　`D 的秩 必须等于 Int〈3〉{} … 当 编译分支 CUDA_CP_ASYNC_ACTIVATED 生效时，SizeInBytes 必须等于 16`

<a id="category-a75d9b18f"></a>

## SM89 编译断言与可接受的形状

- [SM89 gemm · mma_sm89 等模板](sm89-gemm-compile-constraints.md)　`mma_sm89 · Mma`

- [SM89 mma · mma_sm89 等模板](sm89-mma-compile-constraints.md)　`mma_sm89 · Mma`

<a id="category-8315e9053"></a>

## SM90 编译断言与可接受的形状

- [SM90 attention · flash_bwd_kernel_sm90 等模板](sm90-attention-compile-constraints.md)　`ArchTag::kMinComputeCapability 最小为 90 … kStage 可被 kWarpGroupN 整除`

- [SM90 collective · common 等模板（1）](sm90-collective-compile-constraints-1.md)　`common · ::broadcast_row0_operandA_bf16_layout`

- [SM90 collective · sm90_common 等模板（2）](sm90-collective-compile-constraints-2.md)　`sm90_common · ::rs_smem_selector`

- [SM90 collective · sm90_gmma_builder 等模板（3）](sm90-collective-compile-constraints-3.md)　`sm90_gmma_builder · CollectiveBuilder`

- [SM90 collective · sm90_gmma_builder 等模板（4）](sm90-collective-compile-constraints-4.md)　`TileShape_MNK 必须满足编译期静态形状或布局条件 … 当 条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前`

- [SM90 collective · sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input 等模板（5）](sm90-collective-compile-constraints-5.md)　`sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input · ::load`

- [SM90 collective · sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input 等模板（6）](sm90-collective-compile-constraints-6.md)　`(size〈0〉(TileShape{}) % size〈0〉(SwappedSmemLayoutAtomA{})) 必须等于 … SmemCopyAtomA 必须满足void 类型条件`

- [SM90 collective · sm90_mma_array_tma_gmma_ss_warpspecialized 等模板（7）](sm90-collective-compile-constraints-7.md)　`SmemCopyAtomA 必须满足void 类型条件 … A 的消费分片的 mode 1 长度 必须等于 累加器视图的 mode 1 长度`

- [SM90 collective · sm90_mma_array_tma_gmma_ss_warpspecialized_fp8 等模板（8）](sm90-collective-compile-constraints-8.md)　`A 的消费分片的 mode 1 长度 必须等于 累加器视图的 mode 1 长度 … A 的消费分片的 mode 2 长度 必须等于 B 的消费分片的 mode 2 长度`

- [SM90 collective · sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling 等模板（9）](sm90-collective-compile-constraints-9.md)　`A 的消费分片的 mode 2 长度 必须等于 B 的消费分片的 mode 2 长度 … rank(SmemLayoutAux{}) 必须等于 3`

- [SM90 collective · sm90_mma_gated_tma_gmma_ss_warpspecialized 等模板（10）](sm90-collective-compile-constraints-10.md)　`rank(SmemLayoutA{}) 必须等于 3 … (size〈0〉(TileShape{}) % size〈0〉(SmemLayoutAtomScale{})) 必须等于 0`

- [SM90 collective · sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input 等模板（11）](sm90-collective-compile-constraints-11.md)　`(size〈1〉(TileShape{}) % size〈0〉(InternalSmemLayoutAtomB{})) 必须等 … (size〈2〉(TileShape{}) % size〈1〉(InternalSmemLayoutAtomA{})) 必须等`

- [SM90 collective · sm90_mma_multistage_gmma_rs_warpspecialized 等模板（12）](sm90-collective-compile-constraints-12.md)　`(size〈2〉(TileShape{}) % size〈1〉(InternalSmemLayoutAtomA{})) 必须等 … rank(SmemLayoutAtomB{}) 必须等于 2`

- [SM90 collective · sm90_mma_tma_gmma_rs_warpspecialized 等模板（13）](sm90-collective-compile-constraints-13.md)　`InternalSmemCopyAtomA 必须排除void 类型条件 … 以下任选一项：（GmemTiledCopyA、SM90_TMA_LOAD 必须满足“类型相同”）；（GmemTiledC`

- [SM90 collective · sm90_mma_tma_gmma_rs_warpspecialized 等模板（14）](sm90-collective-compile-constraints-14.md)　`sm90_mma_tma_gmma_rs_warpspecialized · CollectiveMma`

- [SM90 collective · sm90_mma_tma_gmma_rs_warpspecialized_mixed_input 等模板（15）](sm90-collective-compile-constraints-15.md)　`B 的消费分片的 mode 1 长度 必须等于 累加器视图的 mode 2 长度 … 同时满足：（0 最大为 K_PIPE_MMAS）；（K_PIPE_MMAS 必须小于 K_PIPE_MAX）`

- [SM90 collective · sm90_mma_tma_gmma_ss 等模板（16）](sm90-collective-compile-constraints-16.md)　`sm90_mma_tma_gmma_ss · ::operator()`

- [SM90 collective · sm90_mma_tma_gmma_ss_warpspecialized 等模板（17）](sm90-collective-compile-constraints-17.md)　`sm90_mma_tma_gmma_ss_warpspecialized · ::mma`

- [SM90 collective · sm90_mma_tma_gmma_ss_warpspecialized_fp8 等模板（18）](sm90-collective-compile-constraints-18.md)　`SmemCopyAtomA 必须满足void 类型条件 … (size〈0〉(TileShape{}) % ScaleGranularityM) 必须等于 0`

- [SM90 collective · sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling 等模板（19）](sm90-collective-compile-constraints-19.md)　`(size〈0〉(TileShape{}) % ScaleGranularityM) 必须等于 0 … 同时满足：（0 最大为 K_PIPE_MMAS）；（K_PIPE_MMAS 必须小于 K_PIPE_MAX）`

- [SM90 collective · sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch 等模板（20）](sm90-collective-compile-constraints-20.md)　`Int〈DispatchPolicy::Stages〉{} 必须等于 A 的共享视图的 mode 2 长度 … 当 编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED 生效时，进入此兜底特化即编译`

- [SM90 collective · sm90_sparse_gmma_builder 等模板（21）](sm90-collective-compile-constraints-21.md)　`sm90_sparse_gmma_builder · CollectiveBuilder`

- [SM90 collective · sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8 等模板（22）](sm90-collective-compile-constraints-22.md)　`rank(SmemLayoutA{}) 必须等于 3 … NumMathWarpGroup 最大为 2`

- [SM90 collective · sm90_wgmma_transpose 等模板（23）](sm90-collective-compile-constraints-23.md)　`NumMathWarpGroup 最大为 2 … 当 编译分支 0，前项的 else 分支 生效时，SmemElementO 的字节数 必须等于 2`

- [SM90 copy · copy_sm90 等模板（1）](sm90-copy-compile-constraints-1.md)　`copy_sm90 · ::copy_stsm`

- [SM90 copy · copy_traits_sm90_tma_swizzle 等模板（2）](sm90-copy-compile-constraints-2.md)　`copy_traits_sm90_tma_swizzle · ::TMA::SmemSwizzleBase get_tma_swizzle_base`

- [SM90 epilogue · sm90_builder 等模板（1）](sm90-epilogue-compile-constraints-1.md)　`sm90_builder · ::sm90_compute_tile_shape_or_override`

- [SM90 epilogue · sm90_epilogue_array_tma_warpspecialized 等模板（2）](sm90-epilogue-compile-constraints-2.md)　`size〈1〉(CtaTileMNK{}) % size〈1〉(shape(EpilogueTile{})) 必须等于 0 … Stages 必须等于 0`

- [SM90 epilogue · sm90_visitor_load_tma_warpspecialized 等模板（3）](sm90-epilogue-compile-constraints-3.md)　`Stages 必须等于 0 … decltype(take〈0,2〉(StrideMNL{})) 必须满足编译期静态形状或布局条件`

- [SM90 epilogue · sm90_visitor_store_tma_warpspecialized 等模板（4）](sm90-epilogue-compile-constraints-4.md)　`decltype(take〈0,2〉(StrideMNL{})) 必须满足编译期静态形状或布局条件 … decltype(warp_layout_MN 的 mode 1 长度)::value 最大为 1`

- [SM90 gemm · copy_sm90 等模板（1）](sm90-gemm-compile-constraints-1.md)　`copy_sm90 · ::copy_stsm`

- [SM90 gemm · mma_sm90 等模板（2）](sm90-gemm-compile-constraints-2.md)　`MajorA 必须等于 GMMA::Major::K … 当 条件分支 (is_same_v〈ElementC, half_t〉)，前项的 else 分支，条件分支 (is_same_v`

- [SM90 gemm · mma_sm90 等模板（3）](sm90-gemm-compile-constraints-3.md)　`mma_sm90 · ::rs_op_selector`

- [SM90 gemm · mma_sm90 等模板（4）](sm90-gemm-compile-constraints-4.md)　`mma_sm90 · ::ss_op_selector`

- [SM90 gemm · mma_sm90 等模板（5）](sm90-gemm-compile-constraints-5.md)　`mma_sm90 · TileShape_MNK`

- [SM90 gemm · mma_sm90_gmma_ext 等模板（6）](sm90-gemm-compile-constraints-6.md)　`tnspA 必须等于 GMMA::Major::K`

- [SM90 gemm · mma_sm90_gmma_sparse_ext 等模板（7）](sm90-gemm-compile-constraints-7.md)　`tnspA 必须等于 GMMA::Major::K … size(rA) 必须等于 Int〈RegNumA〉{}`

- [SM90 gemm · mma_traits_sm90_gmma 等模板（8）](sm90-gemm-compile-constraints-8.md)　`size(rB) 必须等于 Int〈RegNumB〉{} … KernelPtrArrayTmaWarpSpecializedCooperative、typename Collectiv`

- [SM90 gemm · sm90_gemm_array_tma_warpspecialized_cooperative 等模板（9）](sm90-gemm-compile-constraints-9.md)　`KernelPtrArrayTmaWarpSpecializedCooperative、typename Collectiv … 当 编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支 生效时，ra`

- [SM90 gemm · sm90_gemm_tma 等模板（10）](sm90-gemm-compile-constraints-10.md)　`sm90_gemm_tma · ::operator()`

- [SM90 gemm · sm90_gemm_tma_warpspecialized_cooperative 等模板（11）](sm90-gemm-compile-constraints-11.md)　`sm90_gemm_tma_warpspecialized_cooperative · ::operator()`

- [SM90 gemm · sm90_gemm_tma_warpspecialized_with_prefetch 等模板（12）](sm90-gemm-compile-constraints-12.md)　`sm90_gemm_tma_warpspecialized_with_prefetch · ::operator()`

- [SM90 gemm · sm90_gemm_warpspecialized_cooperative 等模板（13）](sm90-gemm-compile-constraints-13.md)　`size(GmemTiledCopyA{}) 必须等于 size(GmemTiledCopyB{}) … tCgC 的 mode 1 长度 必须等于 A 的消费分片的 mode 1 长度`

- [SM90 gemm · wgmma_sm90 等模板（14）](sm90-gemm-compile-constraints-14.md)　`tCgC 的 mode 2 长度 必须等于 B 的消费分片的 mode 1 长度 … size〈1〉(SmemLayoutB{}) 必须等于 cta_tiler 的 mode 2 长度`

- [SM90 mma · mainloop_bwd_sm90_tma_gmma_ws 等模板（1）](sm90-mma-compile-constraints-1.md)　`mainloop_bwd_sm90_tma_gmma_ws · CollectiveMainloopBwdSm90`

- [SM90 mma · mma_sm90 等模板（2）](sm90-mma-compile-constraints-2.md)　`MajorB 必须等于 GMMA::Major::K … size〈2〉(TileShape_MNK{}) 可被 32 整除`

- [SM90 mma · mma_sm90 等模板（3）](sm90-mma-compile-constraints-3.md)　`size〈2〉(TileShape_MNK{}) 可被 32 整除 … 当 条件分支 (is_same_v〈ElementC, half_t〉)，条件分支 (is_same_v〈ElementA, h`

- [SM90 mma · mma_sm90 等模板（4）](sm90-mma-compile-constraints-4.md)　`mma_sm90 · ::ss_op_selector`

- [SM90 mma · mma_sm90 等模板（5）](sm90-mma-compile-constraints-5.md)　`mma_sm90 · TileShape_MNK`

- [SM90 mma · mma_sm90 等模板（6）](sm90-mma-compile-constraints-6.md)　`ElementA 的字节数 必须等于 0 … tnspA 必须等于 GMMA::Major::K`

- [SM90 mma · mma_sm90_gmma_ext 等模板（7）](sm90-mma-compile-constraints-7.md)　`tnspA 必须等于 GMMA::Major::K`

- [SM90 mma · mma_sm90_gmma_sparse 等模板（8）](sm90-mma-compile-constraints-8.md)　`tnspA 必须等于 GMMA::Major::K`

- [SM90 mma · mma_sm90_gmma_sparse_ext 等模板（9）](sm90-mma-compile-constraints-9.md)　`tnspA 必须等于 GMMA::Major::K … M 必须等于 4`

- [SM90 mma · mma_traits_sm90_gmma 等模板（10）](sm90-mma-compile-constraints-10.md)　`S 必须等于 3 … size〈0〉(SmemLayoutB{}) 必须等于 cta_tiler 的 mode 1 长度`

- [SM90 mma · wgmma_tma_sm90 等模板（11）](sm90-mma-compile-constraints-11.md)　`size〈0〉(SmemLayoutB{}) 必须等于 cta_tiler 的 mode 1 长度 … size〈1〉(SmemLayoutB{}) 必须等于 cta_tiler 的 mode 2 长度`

- [SM90 pipeline · sm90_pipeline 等模板](sm90-pipeline-compile-constraints.md)　`sm90_pipeline · PipelineTmaAsync`

- [SM90 primitives · batch_prefill_fp8_sm90 等模板](sm90-primitives-compile-constraints.md)　`HEAD_DIM_QK 必须等于 HEAD_DIM_VO … 以下任选一项：（InputT、cutlass::bfloat16_t 必须满足“类型相同”）；（InputT、cut`

[返回CUTLASS 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
