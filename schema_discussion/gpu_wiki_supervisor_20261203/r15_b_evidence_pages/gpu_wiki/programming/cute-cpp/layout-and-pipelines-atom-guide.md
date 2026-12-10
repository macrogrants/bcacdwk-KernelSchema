# CuTe C++ 的张量视图、atom 和流水 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[BLACKWELL 主循环与回写构件的关联类型](#category-75e5a3051) · [HOPPER 主循环与回写构件的关联类型](#category-9d7eab95e) · [PORTABLE 主循环与回写构件的关联类型](#category-49de9f7ec) · [SM100 主循环与回写构件的关联类型](#category-edcf98a1e) · [SM103 主循环与回写构件的关联类型](#category-1398c80b3) · [SM120 主循环与回写构件的关联类型](#category-cbf3e554d) · [SM50 主循环与回写构件的关联类型](#category-c3daed976) · [SM60 主循环与回写构件的关联类型](#category-d2d6f7312) · [SM61 主循环与回写构件的关联类型](#category-bca1cfd58) · [SM70 主循环与回写构件的关联类型](#category-0c2d3ff60) · [SM72 主循环与回写构件的关联类型](#category-0ddc6d077) · [SM75 主循环与回写构件的关联类型](#category-a39db17c2) · [SM80 主循环与回写构件的关联类型](#category-84a9f99af) · [SM89 主循环与回写构件的关联类型](#category-0a39aaedc) · [SM90 主循环与回写构件的关联类型](#category-2a596255a) · [BLACKWELL 输入、累加、布局和寄存器接口](#category-1c09fb176) · [HOPPER 输入、累加、布局和寄存器接口](#category-68531528e) · [PORTABLE 输入、累加、布局和寄存器接口](#category-1a18788cd) · [SM100 输入、累加、布局和寄存器接口](#category-175f8a7c1) · [SM103 输入、累加、布局和寄存器接口](#category-8d40937b8) · [SM120 输入、累加、布局和寄存器接口](#category-d01936de9) · [SM50 输入、累加、布局和寄存器接口](#category-af4ac366c) · [SM60 输入、累加、布局和寄存器接口](#category-b1080d8c2) · [SM61 输入、累加、布局和寄存器接口](#category-52510397f) · [SM70 输入、累加、布局和寄存器接口](#category-94e9adf3e) · [SM72 输入、累加、布局和寄存器接口](#category-6b9376d68) · [SM75 输入、累加、布局和寄存器接口](#category-165a204da) · [SM80 输入、累加、布局和寄存器接口](#category-dee710a99) · [SM89 输入、累加、布局和寄存器接口](#category-ea1f2122a) · [SM90 输入、累加、布局和寄存器接口](#category-28819e579)

<a id="category-75e5a3051"></a>

## BLACKWELL 主循环与回写构件的关联类型

- [BLACKWELL attention 构建器](blackwell-attention-associated-types.md)　`::main_single … 问题形状类型 ProblemShapeMLA 在此特化采用 decltype(to_bwd_shape(ProblemSha`

- [BLACKWELL collective 构建器](blackwell-collective-associated-types.md)　`ExampleRunner … 坐标到存储偏移的映射 LayoutTagD 在此特化采用 gemm::detail::StrideToLayoutTagC_`

- [BLACKWELL conv 构建器](blackwell-conv-associated-types.md)　`76_blackwell_conv_wgrad … 卷积 kernel 在此以问题形状 ProblemShape、主循环 CollectiveMainloop 和 epilo`

- [BLACKWELL gemm 构建器（1）](blackwell-gemm-associated-types-1.md)　`75_blackwell_grouped_gemm_block_scaled … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [BLACKWELL gemm 构建器（2）](blackwell-gemm-associated-types-2.md)　`79b_blackwell_geforce_nvfp4_nvfp4_gemm … 任务分发或静态调度 KernelSchedule 在此特化采用 gemm::KernelPtrArrayTmaWarpSpe`

- [BLACKWELL gemm 构建器（3）](blackwell-gemm-associated-types-3.md)　`MMA1SMConfig … GEMM kernel 在此以问题形状 Shape〈int,int,int, int〉、主循环 CollectiveMain`

- [BLACKWELL pipeline 构建器](blackwell-pipeline-associated-types.md)　`::256, 1) __global__ static void … 生产消费流水结构 TileSchedulingPipeline 在此特化采用 PipelineCLCFetchAsync〈S`

- [BLACKWELL primitives 构建器](blackwell-primitives-associated-types.md)　`MlaFwdRunner … tile 几何 TileShape 在此特化采用 decltype(make_shape(Options::L, Optio`

<a id="category-9d7eab95e"></a>

## HOPPER 主循环与回写构件的关联类型

- [HOPPER attention 构建器](hopper-attention-associated-types.md)　`::load_cos_sin … 共享内存映射 SmemLayoutVtTransposeTgt 在此特化采用 decltype(composition(Sm`

- [HOPPER collective 构建器](hopper-collective-associated-types.md)　`CollectiveBuilder … 矩阵乘加路径 TiledMmaOut 在此特化采用 TiledMmaPV`

- [HOPPER epilogue 构建器](hopper-epilogue-associated-types.md)　`::main … 张量存储类型 TensorStorage 在此特化采用 typename CollectiveEpilogueTMA::Te`

- [HOPPER gemm 构建器（1）](hopper-gemm-associated-types-1.md)　`69_hopper_int4_fp8_grouped_gemm … 坐标步长 StrideOrder 在此特化采用 typename PermuteTraits〈Permute〉::Strid`

- [HOPPER gemm 构建器（2）](hopper-gemm-associated-types-2.md)　`::make_permute_layout … 坐标步长 StrideOrder 在此特化采用 Step〈Step〈_0〉, Step〈_2〉, Step〈_1,_3〉〉`

- [HOPPER gemm 构建器（3）](hopper-gemm-associated-types-3.md)　`PermuteTraits〈cutlass::layout::Tensor4DPermuteBMM0321ColumnMajor … 坐标步长 StrideDAux 在此特化采用 conditional_t〈IsPtrArray, InternalStrid`

- [HOPPER primitives 构建器](hopper-primitives-associated-types.md)　`::gett_kernel … tile 几何 TileShape 在此特化采用 decltype(make_shape(Options::L, Optio`

<a id="category-49de9f7ec"></a>

## PORTABLE 主循环与回写构件的关联类型

- [PORTABLE attention 构建器](portable-attention-associated-types.md)　`::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast … 元素表示 element_type 在此特化采用 T`

- [PORTABLE collective 构建器](portable-collective-associated-types.md)　`::check_input_datatypes … 流水级 StageCountAuto 在此特化采用 StageCountAutoCarveout〈0〉`

- [PORTABLE conv 构建器（1）](portable-conv-associated-types-1.md)　`ampere_tensorop_conv2dfprop … 最终 kernel 类型 Kernel 在此特化采用 conv::kernel::ImplicitGemmConvoluti`

- [PORTABLE conv 构建器（2）](portable-conv-associated-types-2.md)　`DefaultConv3dDgrad … 标量转换 ScalarConverter 在此特化采用 NumericConverter〈float_e5m2_t, uin`

- [PORTABLE conv 构建器（3）](portable-conv-associated-types-3.md)　`NumericArrayConverter〈cutlass::float_e5m2_t, cutlass::uint2b_t,  … 元素表示 source_element 在此特化采用 half_t`

- [PORTABLE conv 构建器（4）](portable-conv-associated-types-4.md)　`NumericArrayConverter〈float_e5m2_t, cutlass::half_t, 2, Round〉 … 元素表示 source_element 在此特化采用 float`

- [PORTABLE conv 构建器（5）](portable-conv-associated-types-5.md)　`NumericArrayConverterPacked4Element〈float_e5m2_t, float, Round〉 … 缩放表示 ScaleBiasOperand 在此特化采用 Array〈__half2, MmaScaleBiasPair〉`

- [PORTABLE copy 构建器](portable-copy-associated-types.md)　`::main … tile 的表示 TiledNumVal 在此特化采用 decltype(size〈1〉(TiledLayout_TV{})`

- [PORTABLE cub 构建器](portable-cub-associated-types.md)　`pytorch … 元素表示 element_types 在此特化采用 c2h::type_list〈primitive_t, segment〉`

- [PORTABLE epilogue 构建器（1）](portable-epilogue-associated-types-1.md)　`::TEST … 访问器类型与遍历方向 OutputTileIterator 在此特化采用 epilogue::threadblock::Pr`

- [PORTABLE epilogue 构建器（2）](portable-epilogue-associated-types-2.md)　`DefaultEpilogueComplexTensorOpBlas3 … 访问器类型与遍历方向 WarpTileIteratorNotMixed 在此特化采用 epilogue::warp::Til`

- [PORTABLE epilogue 构建器（3）](portable-epilogue-associated-types-3.md)　`DefaultIteratorsTensorOp … 单次访问类型 AccumulatorAccessType 在此特化采用 Array〈 typename WarpTileIt`

- [PORTABLE epilogue 构建器（4）](portable-epilogue-associated-types-4.md)　`EpiloguePlanarComplex::operator() … 坐标到存储偏移的映射 Layout 在此特化采用 行主序`

- [PORTABLE epilogue 构建器（5）](portable-epilogue-associated-types-5.md)　`FragmentIteratorVoltaTensorOp〈WarpShape_, gemm::GemmShape〈32, 32 … 每线程片段类型 FragmentTensor 在此特化采用 Array〈ElementTensor, kCount〉`

- [PORTABLE epilogue 构建器（6）](portable-epilogue-associated-types-6.md)　`LinearCombinationDGelu … 张量引用将元素 Element 与实际布局 Layout 绑定；对同一基址改变布局会改变下标所选的存储位置`

- [PORTABLE epilogue 构建器（7）](portable-epilogue-associated-types-7.md)　`PredicatedTileIteratorPredicates … 张量引用将元素 Element 与实际布局 Layout 绑定；对同一基址改变布局会改变下标所选的存储位置`

- [PORTABLE epilogue 构建器（8）](portable-epilogue-associated-types-8.md)　`TileIteratorTensorOpMixed … 累加器表示 AccumulatorTile 在此特化采用 Array〈 ElementC, TileIterations::`

- [PORTABLE gemm 构建器（1）](portable-gemm-associated-types-1.md)　`batched_gemv … 元素或操作数表示 ElementInput 在此特化采用 double`

- [PORTABLE gemm 构建器（2）](portable-gemm-associated-types-2.md)　`::TEST … 每线程片段类型 WarpFragmentB 随 Operator 的关联类型 FragmentB 改变；本处没有额外固`

- [PORTABLE gemm 构建器（3）](portable-gemm-associated-types-3.md)　`::gemm_iters … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, LongIndex〉`

- [PORTABLE gemm 构建器（4）](portable-gemm-associated-types-4.md)　`AffineRank2RowMajor … 主循环路径 MainloopPipeline 在此特化采用 typename PipelineTmaAsync〈Stages`

- [PORTABLE gemm 构建器（5）](portable-gemm-associated-types-5.md)　`ColumnMajor … 张量引用将元素 Element 与实际布局 Layout 绑定；对同一基址改变布局会改变下标所选的存储位置`

- [PORTABLE gemm 构建器（6）](portable-gemm-associated-types-6.md)　`Conv3dDgradFilterTileAccessIteratorOptimized … 回写路径 Epilogue 在此特化采用 typename epilogue::threadblock::DefaultEp`

- [PORTABLE gemm 构建器（7）](portable-gemm-associated-types-7.md)　`DefaultConv2dWgradFusion … 最终 kernel 类型 GemmKernel 在此特化采用 GemmWithAbsMax〈 typename GemmBa`

- [PORTABLE gemm 构建器（8）](portable-gemm-associated-types-8.md)　`DefaultGemmWithAbsMax … LoadInstructionShape 的M/N/K 形状在该实例绑定为 GemmShape〈InstructionSha`

- [PORTABLE gemm 构建器（9）](portable-gemm-associated-types-9.md)　`DefaultMmaWithReduction … 每线程片段类型 WarpFragmentB 随 Operator 的关联类型 FragmentB 改变；本处没有额外固`

- [PORTABLE gemm 构建器（10）](portable-gemm-associated-types-10.md)　`DepthwiseFpropPipelined::operator() … 矩阵原子类型 WGMMA_OP 在此特化采用 typename Fp8MmaSelector〈ElementA, Eleme`

- [PORTABLE gemm 构建器（11）](portable-gemm-associated-types-11.md)　`FpropScaleBiasReluTransform … 元素或操作数表示 ElementZero 在此特化采用 std::conditional_t〈 has_zero, type`

- [PORTABLE gemm 构建器（12）](portable-gemm-associated-types-12.md)　`GemmUniversal3xOperation::update_arguments_ … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index〉`

- [PORTABLE gemm 构建器（13）](portable-gemm-associated-types-13.md)　`GenericBarrier … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index〉`

- [PORTABLE gemm 构建器（14）](portable-gemm-associated-types-14.md)　`ImplicitGemmConvolution … 坐标到存储偏移的映射 Layout 在此特化采用 行主序`

- [PORTABLE gemm 构建器（15）](portable-gemm-associated-types-15.md)　`Matrix〈Element_, 1, 2〉 … 张量引用将元素 Operator::ElementB 与实际布局 Operator::LayoutB 绑定；对同一基址改变`

- [PORTABLE gemm 构建器（16）](portable-gemm-associated-types-16.md)　`MmaMainloopFusionBase … 矩阵乘加路径 MmaOperandC 随 ArchMmaOperator 的关联类型 FragmentC 改变；本处没`

- [PORTABLE gemm 构建器（17）](portable-gemm-associated-types-17.md)　`MmaTensorOp::operator() … 问题形状类型 UnderlyingProblemShape 在此特化采用 ProblemShape_`

- [PORTABLE gemm 构建器（18）](portable-gemm-associated-types-18.md)　`MoEProblemShape … 标量转换 ScalarConverter 在此特化采用 NumericConverter〈float, int8_t, Ro`

- [PORTABLE gemm 构建器（19）](portable-gemm-associated-types-19.md)　`NumericArrayConverter〈float, int8_t, N, Round〉 … 元素表示 source_element 在此特化采用 bfloat16_t`

- [PORTABLE gemm 构建器（20）](portable-gemm-associated-types-20.md)　`NumericArrayConverterPacked4Element〈float_e5m2_t, cutlass::float … 迭代计数配置 Iterations 在此特化采用 layout::PitchLinearShape〈 Detail::War`

- [PORTABLE gemm 构建器（21）](portable-gemm-associated-types-21.md)　`PitchLinearWarpRakedThreadMap::Detail … 张量引用将元素 Element 与实际布局 Layout 绑定；对同一基址改变布局会改变下标所选的存储位置`

- [PORTABLE gemm 构建器（22）](portable-gemm-associated-types-22.md)　`PredicatedTileIterator〈Shape_, Element_, layout::AffineRank2RowM … 张量引用将元素 Element 与实际布局 Layout 绑定；对同一基址改变布局会改变下标所选的存储位置`

- [PORTABLE gemm 构建器（23）](portable-gemm-associated-types-23.md)　`RegularTileIterator〈Shape_, Element_, layout::PitchLinear, Advan … 坐标到存储偏移的映射 StrideToLayoutTagC_t 在此特化采用 typename StrideToLayout`

- [PORTABLE gemm 构建器（24）](portable-gemm-associated-types-24.md)　`StructuredSparseCompressorUtility::structure_sparse_zero_mask_fi … 所引用的元素和地址布局 NonConstTensorRef 在此特化采用 TensorRefPlanarComplex〈 t`

- [PORTABLE gemm 构建器（25）](portable-gemm-associated-types-25.md)　`TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef〈E … 访问器类型与遍历方向 SmemTileIterator 在此特化采用 transform::threadblock::Reg`

- [PORTABLE gemm 构建器（26）](portable-gemm-associated-types-26.md)　`TiledCopy … 元素表示 iter_element_t 在此特化采用 typename iter_element〈T〉::type`

- [PORTABLE gemm 构建器（27）](portable-gemm-associated-types-27.md)　`iter_e … 坐标到存储偏移的映射 LayoutScaleZero 随 Mma::IteratorScale 的关联类型 Layout`

- [PORTABLE mma 构建器](portable-mma-associated-types.md)　`::mma_unpack … 坐标到存储偏移的映射 ThrLayoutVMNK 在此特化采用 decltype(tiled_product(AtomThr`

- [PORTABLE nccl 构建器](portable-nccl-associated-types.md)　`ncclSymPtr … 元素或操作数表示 ElementType 在此特化采用 T`

- [PORTABLE pipeline 构建器](portable-pipeline-associated-types.md)　`::384, 1) __global__ static void … 主循环路径 MainloopPipeline 在此特化采用 typename PipelineTmaAsync〈Stages`

- [PORTABLE primitives 构建器（1）](portable-primitives-associated-types-1.md)　`ampere_wgrad_mainloop_fusion … 坐标步长 InternalStrideC 在此特化采用 remove_pointer_t〈StrideC〉`

- [PORTABLE primitives 构建器（2）](portable-primitives-associated-types-2.md)　`::test … 坐标到存储偏移的映射 Layout 在此特化采用 行主序`

- [PORTABLE primitives 构建器（3）](portable-primitives-associated-types-3.md)　`Matrix〈Element_, 4, 2〉 … 张量引用将元素 Element 与实际布局 Layout 绑定；对同一基址改变布局会改变下标所选的存储位置`

- [PORTABLE primitives 构建器（4）](portable-primitives-associated-types-4.md)　`TensorCopyDiagonalInFunc … 元素表示 element_type 在此特化采用 T`

- [PORTABLE primitives 构建器（5）](portable-primitives-associated-types-5.md)　`array … 元素表示 element_type 在此特化采用 short`

- [PORTABLE reduce 构建器](portable-reduce-associated-types.md)　`::TEST … 策略类型 SingleTilePolicy 在此特化采用 ReducePolicy`

- [PORTABLE thrust 构建器](portable-thrust-associated-types.md)　`zip_transform … 元素表示 element_type 在此特化采用 void（此别名无该类型的值）`

<a id="category-edcf98a1e"></a>

## SM100 主循环与回写构件的关联类型

- [SM100 attention 构建器](sm100-attention-associated-types.md)　`::FMHACutlassSM100Run … 回写路径 EpilogueLinearCombination 在此特化采用 epilogue::thread::Linear`

- [SM100 collective 构建器（1）](sm100-collective-associated-types-1.md)　`::check_input_datatypes … 缩放表示 Scaler 在此特化采用 integral_constant〈uint32_t, ScalingFactor〉`

- [SM100 collective 构建器（2）](sm100-collective-associated-types-2.md)　`::mma … SmemTileShape 的形状在该实例绑定为 Shape〈BlockTileA_M, BlockTileB_N, Blo`

- [SM100 collective 构建器（3）](sm100-collective-associated-types-3.md)　`CollectiveBuilder … 元素或操作数表示 ArrayElementB 在此特化采用 conditional_t〈IsRuntimeDataTypeB`

- [SM100 collective 构建器（4）](sm100-collective-associated-types-4.md)　`CollectiveMma … 矩阵乘加路径 Mma2AccumPipelineStorage 随 Mma2AccumPipeline 的关联类型 Sh`

- [SM100 collective 构建器（5）](sm100-collective-associated-types-5.md)　`SharedStorage … 同步对象 BarrierTypeDelta 随 MainloopPipelineDelta 的关联类型 Producer`

- [SM100 epilogue 构建器（1）](sm100-epilogue-associated-types-1.md)　`nvf4_nvf4_f16_nvfp4_epilogue … 回写路径 ThreadEpilogueOp 在此特化采用 typename epilogue::fusion::Fusion`

- [SM100 epilogue 构建器（2）](sm100-epilogue-associated-types-2.md)　`CollectiveEpilogue … 同步对象 BarrierType 随 EpiloadPipeline 的关联类型 ProducerBarrierType`

- [SM100 gemm 构建器（1）](sm100-gemm-associated-types-1.md)　`sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fus … 任务分发或静态调度 KernelSchedule 在此特化采用 gemm::KernelPtrArrayTmaWarpSpe`

- [SM100 gemm 构建器（2）](sm100-gemm-associated-types-2.md)　`sm100_conv1d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_f … 卷积 kernel 在此以问题形状 ProblemShape、主循环 CollectiveMainloop 和 epilo`

- [SM100 gemm 构建器（3）](sm100-gemm-associated-types-3.md)　`sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm … 卷积 kernel 在此以问题形状 ProblemShape、主循环 CollectiveMainloop 和 epilo`

- [SM100 gemm 构建器（4）](sm100-gemm-associated-types-4.md)　`sm100_conv2d_dgrad_implicit_gemm_f8_f8_bf16_tensorop_f32 … 坐标到存储偏移的映射 LayoutScalar 在此特化采用 layout::PackedVectorLayout`

- [SM100 gemm 构建器（5）](sm100-gemm-associated-types-5.md)　`::genericFp8GemmKernelLauncherSm100 … 矩阵原子类型 MMA_ScaleFactor 在此特化采用 SM100_MMA_MXF4_SS〈a_type, b_type`

- [SM100 gemm 构建器（6）](sm100-gemm-associated-types-6.md)　`MMA_Traits〈SM100_MMA_MXF4_2x1SM_SS〈a_type, b_type, c_type, sf_ty … 同步对象 LoadOrderBarrierStorage 随 LoadOrderBarrier 的关联类型 Shared`

- [SM100 gemm 构建器（7）](sm100-gemm-associated-types-7.md)　`SharedStorage::PipelineStorage … 主循环路径 MainloopTensorStorage 随 CollectiveMainloop 的关联类型 Tenso`

- [SM100 gemm 构建器（8）](sm100-gemm-associated-types-8.md)　`SharedStorage::TensorStorage … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（9）](sm100-gemm-associated-types-9.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（10）](sm100-gemm-associated-types-10.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（11）](sm100-gemm-associated-types-11.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（12）](sm100-gemm-associated-types-12.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（13）](sm100-gemm-associated-types-13.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（14）](sm100-gemm-associated-types-14.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（15）](sm100-gemm-associated-types-15.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（16）](sm100-gemm-associated-types-16.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（17）](sm100-gemm-associated-types-17.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（18）](sm100-gemm-associated-types-18.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（19）](sm100-gemm-associated-types-19.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_ … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（20）](sm100-gemm-associated-types-20.md)　`cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_f32_f32_256x256x … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（21）](sm100-gemm-associated-types-21.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_128x128 … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（22）](sm100-gemm-associated-types-22.md)　`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_void_f16_256x128 … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（23）](sm100-gemm-associated-types-23.md)　`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f32_f32_256x128x … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（24）](sm100-gemm-associated-types-24.md)　`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f32_256x64x … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 gemm 构建器（25）](sm100-gemm-associated-types-25.md)　`cutlass3x_sm100_sptensorop_spgemm_f32_f32_f32_void_f32_128x64x32 … GEMM kernel 在此以问题形状 Shape〈int,int,int,int〉、主循环 CollectiveMainl`

- [SM100 mma 构建器](sm100-mma-associated-types.md)　`::get_utccp_smem_desc_tensor … 坐标到存储偏移的映射 Layout_SW128_SpAtom 在此特化采用 typename conditional〈tns`

- [SM100 pipeline 构建器](sm100-pipeline-associated-types.md)　`PipelineCLCFetchAsyncSharedStorage … 生产消费流水结构 PipelineCLCFetchAsyncPipelineState 在此特化采用 PipelineSta`

- [SM100 primitives 构建器](sm100-primitives-associated-types.md)　`::run_fwd_for_small_topk_phase1_kernel … 共享内存映射 SmemLayoutS 在此特化采用 decltype(coalesce(tile_to_shape( UMM`

<a id="category-1398c80b3"></a>

## SM103 主循环与回写构件的关联类型

- [SM103 collective 构建器](sm103-collective-associated-types.md)　`::load_ab … 元素或操作数表示 ArrayElementB 在此特化采用 conditional_t〈IsRuntimeDataTypeB`

- [SM103 gemm 构建器（1）](sm103-gemm-associated-types-1.md)　`90_sm103_fp4_ultra_grouped_gemm … 生产消费流水结构 AccumulatorPipelineStorage 随 AccumulatorPipeline 的关联`

- [SM103 gemm 构建器（2）](sm103-gemm-associated-types-2.md)　`SharedStorage::TensorMapStorage … 元素或操作数表示 ElementOutput 在此特化采用 typename platform::conditional〈`

- [SM103 primitives 构建器](sm103-primitives-associated-types.md)　`Sm103BlockScaledConfig … 坐标到存储偏移的映射 LayoutSF 在此特化采用 decltype(tile_to_shape(SfAtom{}, ma`

<a id="category-cbf3e554d"></a>

## SM120 主循环与回写构件的关联类型

- [SM120 attention 构建器](sm120-attention-associated-types.md)　`::attention_kernel_ws … SFBRegisters 需要 1 份 RegTypeSF，即该操作数接口的数组长度`

- [SM120 collective 构建器（1）](sm120-collective-associated-types-1.md)　`::load … 坐标到存储偏移的映射 AtomLayoutSFA_TV 随 Atom::Traits 的关联类型 SFALayout`

- [SM120 collective 构建器（2）](sm120-collective-associated-types-2.md)　`::thrfrg_SFA … 共享内存映射 SmemLayoutAtomE 在此特化采用 ComposedLayout〈Swizzle〈0,4,3〉, s`

- [SM120 epilogue 构建器（1）](sm120-epilogue-associated-types-1.md)　`::sm120_get_epilogue_smem_swizzle_layout_atom … TileShape 的形状在该实例绑定为 128×128×256`

- [SM120 epilogue 构建器（2）](sm120-epilogue-associated-types-2.md)　`kernel_4 … GEMM 选 ArchTag / OpClassMainLoop`

- [SM120 gemm 构建器（1）](sm120-gemm-associated-types-1.md)　`sm120_gemm_f4_f4_f16_tensor_op … SFBRegisters 需要 1 份 uint8_t，即该操作数接口的数组长度`

- [SM120 gemm 构建器（2）](sm120-gemm-associated-types-2.md)　`SM120_SPARSE_16x8x64_TN_VS〈float_e2m1_t, float_e3m2_t, float, fl … 坐标到存储偏移的映射 LayoutSFB 随 Gemm::GemmKernel::CollectiveMainloop 的`

- [SM120 gemm 构建器（3）](sm120-gemm-associated-types-3.md)　`group_gemm … TileShape 的形状在该实例绑定为 128×32×256`

- [SM120 mma 构建器（1）](sm120-mma-associated-types-1.md)　`MMA_Traits〈SM120::BLOCKSCALED::SM120_16x8x32_TN_VS〈a_type, b_typ … SFBRegisters 需要 1 份 uint8_t，即该操作数接口的数组长度`

- [SM120 mma 构建器（2）](sm120-mma-associated-types-2.md)　`SM120_SPARSE_16x8x64_TN_VS〈float_e2m3_t, float_e3m2_t, float, fl … SFBRegisters 需要 1 份 uint8_t，即该操作数接口的数组长度`

- [SM120 primitives 构建器](sm120-primitives-associated-types.md)　`::launch_bmm … 共享内存映射 SmemLayoutD 在此特化采用 decltype(tile_to_shape( SmemLayoutAt`

<a id="category-c3daed976"></a>

## SM50 主循环与回写构件的关联类型

- [SM50 gemm 构建器](sm50-gemm-associated-types.md)　`sm50_gemm_f32_f32_f32_simt … 矩阵乘加路径 MmaOp 在此特化采用 arch::Mma〈 gemm::GemmShape〈1,1,1〉, 1, Elem`

<a id="category-d2d6f7312"></a>

## SM60 主循环与回写构件的关联类型

- [SM60 conv 构建器](sm60-conv-associated-types.md)　`depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_ … 矩阵原子类型 MMAOp 在此特化采用 arch::OpClassSimt`

- [SM60 epilogue 构建器](sm60-epilogue-associated-types.md)　`::TEST … 回写路径 Epilogue 在此特化采用 typename epilogue::threadblock::DefaultEp`

- [SM60 gemm 构建器](sm60-gemm-associated-types.md)　`depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_ … 矩阵乘加路径 Mma 在此特化采用 arch::Mma〈 gemm::GemmShape〈1,2,1〉, 1, half_t`

<a id="category-bca1cfd58"></a>

## SM61 主循环与回写构件的关联类型

- [SM61 epilogue 构建器](sm61-epilogue-associated-types.md)　`::TEST … 回写路径 Epilogue 在此特化采用 typename epilogue::threadblock::DefaultEp`

- [SM61 gemm 构建器](sm61-gemm-associated-types.md)　`sm61_gemm_s8_s8_s32_simt … 矩阵乘加路径 ArchMmaOperator 在此特化采用 arch::Mma〈 gemm::GemmShape〈1,1,4`

<a id="category-0c2d3ff60"></a>

## SM70 主循环与回写构件的关联类型

- [SM70 collective 构建器](sm70-collective-associated-types.md)　`CollectiveMma … 共享内存映射 SmemLayoutB 在此特化采用 decltype(tile_to_shape( SmemLayoutAt`

- [SM70 conv 构建器](sm70-conv-associated-types.md)　`::Conv2dFpropSM70TestResidualBlock … 回写路径 EpilogueOutputOp 在此特化采用 epilogue::thread::LinearCombinati`

- [SM70 epilogue 构建器](sm70-epilogue-associated-types.md)　`::TEST … 对齐要求 AlignmentType 在此特化采用 typename uint_bit〈sizeof_bits〈Elemen`

- [SM70 gemm 构建器](sm70-gemm-associated-types.md)　`gemm_sm70 … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index, LongIndex〉`

- [SM70 primitives 构建器](sm70-primitives-associated-types.md)　`::add_pointer_offset … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index, LongIndex〉`

<a id="category-0ddc6d077"></a>

## SM72 主循环与回写构件的关联类型

- [SM72 gemm 构建器](sm72-gemm-associated-types.md)　`wmma_sm72 … 运算类型 WmmaTensorOp 在此特化采用 typename gemm::warp::DefaultMmaTensor`

<a id="category-a39db17c2"></a>

## SM75 主循环与回写构件的关联类型

- [SM75 conv 构建器](sm75-conv-associated-types.md)　`conv2d_fprop_with_broadcast_sm75 … 坐标到存储偏移的映射 SmemAccumulatorLayout 在此特化采用 layout::ColumnMajorInt`

- [SM75 gemm 构建器](sm75-gemm-associated-types.md)　`mma_pipelined_wmma_sm75 … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index, LongIndex〉`

- [SM75 mma 构建器](sm75-mma-associated-types.md)　`::operator() … 每线程片段类型 WmmaFragmentC 在此特化采用 nvcuda::wmma::fragment〈 nvcuda::w`

- [SM75 primitives 构建器](sm75-primitives-associated-types.md)　`ColumnMajorTensorOpMultiplicandCongruous … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index, LongIndex〉`

<a id="category-84a9f99af"></a>

## SM80 主循环与回写构件的关联类型

- [SM80 attention 构建器](sm80-attention-associated-types.md)　`::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80 … 任务分发或静态调度 TileSchedulerParams 随 TileScheduler 的关联类型 Params`

- [SM80 collective 构建器](sm80-collective-associated-types.md)　`CollectiveInverse::blockwise_diagonal_inversed_16x16_to_32x32 … 共享内存映射 SmemLayoutB 在此特化采用 decltype(tile_to_shape( SmemLayoutAt`

- [SM80 conv 构建器](sm80-conv-associated-types.md)　`::Conv2dFpropSM80TestResidualBlock … 坐标到存储偏移的映射 SmemAccumulatorLayout 在此特化采用 layout::ColumnMajorInt`

- [SM80 gemm 构建器（1）](sm80-gemm-associated-types-1.md)　`sm80_gemm_f64_f64_f64_tensor_op_f64 … 矩阵乘加路径 MmaPolicy 在此特化采用 MmaPolicy〈 MmaWarpSimt, MatrixShape〈Sh`

- [SM80 gemm 构建器（2）](sm80-gemm-associated-types-2.md)　`DefaultMmaCore … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index, LongIndex〉`

- [SM80 primitives 构建器](sm80-primitives-associated-types.md)　`ColumnMajorTensorOpMultiplicand64bCrosswise … 坐标步长 Stride 在此特化采用 Coord〈kStrideRank, Index, LongIndex〉`

<a id="category-0a39aaedc"></a>

## SM89 主循环与回写构件的关联类型

- [SM89 gemm 构建器](sm89-gemm-associated-types.md)　`::TEST … 矩阵乘加路径 TiledMma 在此特化采用 TiledMMA〈MMA_Atom_Arch, ThreadLayoutMNK`

<a id="category-2a596255a"></a>

## SM90 主循环与回写构件的关联类型

- [SM90 attention 构建器](sm90-attention-associated-types.md)　`::BatchFP8PrefillWithPagedKVCacheKernelTraitsDispatched … 任务分发或静态调度 TileSchedulerParams 随 TileScheduler 的关联类型 Params`

- [SM90 collective 构建器（1）](sm90-collective-associated-types-1.md)　`::copy_A_and_extra_info … 坐标到存储偏移的映射 AtomLayoutE_TV 随 TiledMma::Atom::Traits 的关联类型 ELa`

- [SM90 collective 构建器（2）](sm90-collective-associated-types-2.md)　`::thrfrg_E … 元素或操作数表示 TmaInternalElementB 在此特化采用 conditional_t〈is_same_v〈fl`

- [SM90 collective 构建器（3）](sm90-collective-associated-types-3.md)　`CollectiveMma … 共享内存映射 SmemLayoutB 随 CollectiveInterMma1 的关联类型 SmemLayoutA`

- [SM90 copy 构建器](sm90-copy-associated-types.md)　`AuxTmaParams … 坐标步长 GmemStrides 在此特化采用 GmemTmaBasisStrides_`

- [SM90 epilogue 构建器（1）](sm90-epilogue-associated-types-1.md)　`::store … 共享内存映射 SmemLayoutTma 在此特化采用 decltype(tile_to_shape( SmemLayout`

- [SM90 epilogue 构建器（2）](sm90-epilogue-associated-types-2.md)　`Sm90AuxLoad::ConsumerStoreCallbacks::previsit … 坐标步长 GmemStrideTypeD 在此特化采用 gemm::TagToStrideC_t〈GmemLayoutTag`

- [SM90 epilogue 构建器（3）](sm90-epilogue-associated-types-3.md)　`UnusedFusionOp … 元素表示 get_element_aux_t 在此特化采用 typename detail::get_element_aux`

- [SM90 gemm 构建器（1）](sm90-gemm-associated-types-1.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong … TileShape_MNK 的形状在该实例绑定为 256×128×128`

- [SM90 gemm 构建器（2）](sm90-gemm-associated-types-2.md)　`sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_coo … TileShape_MNK 的形状在该实例绑定为 256×128×64`

- [SM90 gemm 构建器（3）](sm90-gemm-associated-types-3.md)　`sm90_gemm_f8_f8_f32_tensor_op_fp32 … 任务分发或静态调度 KernelScheduleType 在此特化采用 conditional_t〈size〈0〉(CTAS`

- [SM90 gemm 构建器（4）](sm90-gemm-associated-types-4.md)　`::sm90_fp8_gemm_1d1d_impl … 标量转换 ScalarBeta 在此特化采用 HostScalarBroadcast〈1〉`

- [SM90 gemm 构建器（5）](sm90-gemm-associated-types-5.md)　`HostReduce … 回写路径 EpilogueTensorStorage 随 CollectiveEpilogue 的关联类型 Tensor`

- [SM90 gemm 构建器（6）](sm90-gemm-associated-types-6.md)　`SharedStorage … 回写路径 EpilogueTensorStorage 随 CollectiveEpilogue 的关联类型 Tensor`

- [SM90 gemm 构建器（7）](sm90-gemm-associated-types-7.md)　`SharedStorage::TensorStorage … TileShape_MNK 的形状在该实例绑定为 128×128×64`

- [SM90 mma 构建器](sm90-mma-associated-types.md)　`CollectiveMainloopBwdSm90 … ABLayout 的坐标映射在该实例绑定为 Layout〈Shape 〈_128,Shape 〈Int〈M〉,Int〈K〉〉`

- [SM90 pipeline 构建器](sm90-pipeline-associated-types.md)　`OrderedSequenceBarrierSharedStorage … 同步对象 ConsumerBarrierType 在此特化采用 EmptyBarrier::ValueType`

- [SM90 primitives 构建器](sm90-primitives-associated-types.md)　`traits … 坐标到存储偏移的映射 rP0Layout 在此特化采用 decltype(layout(partition_fragment`

<a id="category-1c09fb176"></a>

## BLACKWELL 输入、累加、布局和寄存器接口

- [BLACKWELL collective ExampleRunner](blackwell-collective-operand-bindings.md)　`ExampleRunner`

- [BLACKWELL conv 76_blackwell_conv_dgrad](blackwell-conv-operand-bindings.md)　`76_blackwell_conv_dgrad … 76_blackwell_conv_wgrad`

- [BLACKWELL gemm 70_blackwell_fp16_gemm](blackwell-gemm-operand-bindings-1.md)　`70_blackwell_fp16_gemm … FwdRunner`

- [BLACKWELL gemm FwdRunner](blackwell-gemm-operand-bindings-2.md)　`FwdRunner … ExampleRunner`

- [BLACKWELL gemm ExampleRunner](blackwell-gemm-operand-bindings-3.md)　`ExampleRunner … SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_S`

- [BLACKWELL pipeline SM100_Verify_PipelineClusterLaunch](blackwell-pipeline-operand-bindings.md)　`SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_S … SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_S`

<a id="category-68531528e"></a>

## HOPPER 输入、累加、布局和寄存器接口

- [HOPPER collective ::convert_to_gmma_rs](hopper-collective-operand-bindings.md)　`::convert_to_gmma_rs`

- [HOPPER epilogue ::main](hopper-epilogue-operand-bindings.md)　`::main … CollectiveEpilogueBwdGQA`

- [HOPPER gemm 113_hopper_gemm_fused_act](hopper-gemm-operand-bindings-1.md)　`113_hopper_gemm_fused_act … ::gett_epilogue`

- [HOPPER gemm ::gett_mainloop](hopper-gemm-operand-bindings-2.md)　`::gett_mainloop … ::fmha_reference_kernel`

<a id="category-1a18788cd"></a>

## PORTABLE 输入、累加、布局和寄存器接口

- [PORTABLE collective ::check_input_datatypes](portable-collective-operand-bindings.md)　`::check_input_datatypes … GmmaFP8Accumulation::operator()`

- [PORTABLE conv ConvUniversalAdapter](portable-conv-operand-bindings-1.md)　`ConvUniversalAdapter … Conv3dWithBroadcastReferenceOp`

- [PORTABLE conv Conv3dWithBroadcastReferenceOp](portable-conv-operand-bindings-2.md)　`Conv3dWithBroadcastReferenceOp … ConvReferenceImpl`

- [PORTABLE copy Copy_Traits<SM70_RED_ADD_NOFTZ_F16](portable-copy-operand-bindings.md)　`Copy_Traits〈SM70_RED_ADD_NOFTZ_F16〉 … Copy_Traits〈UniversalCopy〈S,D〉〉`

- [PORTABLE epilogue ImplicitGemmConvolutionWithFusedEp](portable-epilogue-operand-bindings-1.md)　`ImplicitGemmConvolutionWithFusedEpilogue … SharedLoadIteratorMixed〈ThreadMap_, Element_, 32, 16, 8, 8, fals`

- [PORTABLE epilogue SharedLoadIteratorMixed<ThreadMap_](portable-epilogue-operand-bindings-2.md)　`SharedLoadIteratorMixed〈ThreadMap_, Element_, 32, OutputSizeBits … LinearCombinationBiasElementwise`

- [PORTABLE epilogue LinearCombinationPerChannelScaling](portable-epilogue-operand-bindings-3.md)　`LinearCombinationPerChannelScalingBiasElementwise … EpilogueBase`

- [PORTABLE epilogue EpilogueBase](portable-epilogue-operand-bindings-4.md)　`EpilogueBase … PredicatedTileIteratorPredicates`

- [PORTABLE epilogue PredicatedTileIteratorStridedDgrad](portable-epilogue-operand-bindings-5.md)　`PredicatedTileIteratorStridedDgrad … Epilogue_thread_linear_combination_gelu_taylor / device_side_f16`

- [PORTABLE epilogue Epilogue_thread_linear_combination](portable-epilogue-operand-bindings-6.md)　`Epilogue_thread_linear_combination_planar_complex / f16_f16 … SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x`

- [PORTABLE epilogue SM75_Epilogue_threadblock_epilogue](portable-epilogue-operand-bindings-7.md)　`SM75_Epilogue_threadblock_epilogue / mixed_f16_f32_tensor_op_64x … SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128`

- [PORTABLE epilogue SM70_Epilogue_threadblock_epilogue](portable-epilogue-operand-bindings-8.md)　`SM70_Epilogue_threadblock_epilogue / f16_f32_volta_tensor_op_128 … SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x64_`

- [PORTABLE epilogue SM75_Epilogue_with_reduction_threa](portable-epilogue-operand-bindings-9.md)　`SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x64_ … PredicatedTileIterator / tensor_op_64x64x32_64x64x8`

- [PORTABLE epilogue PredicatedTileIterator / volta_ten](portable-epilogue-operand-bindings-10.md)　`PredicatedTileIterator / volta_tensor_op_128x256x32_64x64x4 … SM75_gemm_threadblock_epilogue_workspace / tensor_op_128x128_64x`

- [PORTABLE gemm UniversalCopy](portable-gemm-operand-bindings-1.md)　`UniversalCopy … DefaultGemmConfiguration〈 arch::OpClassTensorOp, arch::Sm75, int`

- [PORTABLE gemm DefaultGemmConfiguration< arch::Op](portable-gemm-operand-bindings-2.md)　`DefaultGemmConfiguration〈 arch::OpClassTensorOp, arch::Sm75, int … MainloopSm80ArrayCpAsync`

- [PORTABLE gemm MainloopSm80CpAsync](portable-gemm-operand-bindings-3.md)　`MainloopSm80CpAsync … SparseMmaTensorOp`

- [PORTABLE gemm MmaTensorOp](portable-gemm-operand-bindings-4.md)　`MmaTensorOp … PredicatedTileAccessIteratorPredicates`

- [PORTABLE gemm PredicatedTileAccessIterator2dThre](portable-gemm-operand-bindings-5.md)　`PredicatedTileAccessIterator2dThreadTile … B2bFusedGemmRun`

- [PORTABLE gemm B2bFusedGemmRun](portable-gemm-operand-bindings-6.md)　`B2bFusedGemmRun … Testbed`

- [PORTABLE gemm Testbed](portable-gemm-operand-bindings-7.md)　`Testbed … DefaultWarpIteratorAFromSharedMemory〈 WarpShape, cutlass::gemm::`

- [PORTABLE gemm DefaultWarpIteratorAFromSharedMemo](portable-gemm-operand-bindings-8.md)　`DefaultWarpIteratorAFromSharedMemory〈 WarpShape, cutlass::gemm:: … BaseTestbed`

- [PORTABLE gemm 65_distributed_gemm](portable-gemm-operand-bindings-9.md)　`65_distributed_gemm … Conv3dFpropFilterTileAccessIteratorOptimized`

- [PORTABLE gemm Conv3dWgradActivationTileAccessIte](portable-gemm-operand-bindings-10.md)　`Conv3dWgradActivationTileAccessIteratorAnalytic … DefaultGemmConfiguration〈 arch::OpClassTensorOp, arch::Sm80, int`

- [PORTABLE gemm DefaultGemmConfiguration< arch::Op](portable-gemm-operand-bindings-11.md)　`DefaultGemmConfiguration〈 arch::OpClassTensorOp, arch::Sm80, int … GemvBlockScaled`

- [PORTABLE gemm Rank2K](portable-gemm-operand-bindings-12.md)　`Rank2K … MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling`

- [PORTABLE gemm MainloopSm120ArrayTmaWarpSpecializ](portable-gemm-operand-bindings-13.md)　`MainloopSm120ArrayTmaWarpSpecializedBlockwiseScaling … MainloopSm90TmaGmma`

- [PORTABLE gemm MainloopSm90TmaGmma](portable-gemm-operand-bindings-14.md)　`MainloopSm90TmaGmma … Rank2KUniversal`

- [PORTABLE gemm Rank2KUniversal](portable-gemm-operand-bindings-15.md)　`Rank2KUniversal … MmaSimtTileIterator〈Shape_, Operand::kB, Element_, layout::Colum`

- [PORTABLE gemm MmaSimtTileIterator<Shape_, Operan](portable-gemm-operand-bindings-16.md)　`MmaSimtTileIterator〈Shape_, Operand::kB, Element_, layout::RowMa … Quaternion`

- [PORTABLE gemm ReduceSplitK](portable-gemm-operand-bindings-17.md)　`ReduceSplitK … PredicatedTileIterator〈Shape_, Element_, layout::PitchLinear, Ad`

- [PORTABLE gemm PredicatedTileIterator<Shape_, Ele](portable-gemm-operand-bindings-18.md)　`PredicatedTileIterator〈Shape_, Element_, layout::PitchLinear, Ad … HostCollectiveEpilogue`

- [PORTABLE gemm HostCollectiveEpilogue](portable-gemm-operand-bindings-19.md)　`HostCollectiveEpilogue … MultistageTestbed`

- [PORTABLE gemm MultistageInterleavedTestbed](portable-gemm-operand-bindings-20.md)　`MultistageInterleavedTestbed … ::TestRank2kUniversal`

- [PORTABLE gemm TestbedRank2KUniversal](portable-gemm-operand-bindings-21.md)　`TestbedRank2KUniversal … SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp32_fp32_2N_2K`

- [PORTABLE gemm SM50_batched_gemv_threadblock / 4x](portable-gemm-operand-bindings-22.md)　`SM50_batched_gemv_threadblock / 4x1x64x64_crc_fp32_fp32_2N_2K … SM90_Verify_PipelineAsync / Cluster1x4_Stage2`

- [PORTABLE gemm SM90_Verify_PipelineAsync / Cluste](portable-gemm-operand-bindings-23.md)　`SM90_Verify_PipelineAsync / Cluster1x4_Stage7 … SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage7`

- [PORTABLE gemm SM90_Verify_PipelineTmaAsync_WS_Pe](portable-gemm-operand-bindings-24.md)　`SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x4_Stage2 … GemmGroupedOperation`

- [PORTABLE gemm GemmOperation](portable-gemm-operand-bindings-25.md)　`GemmOperation … ConvReferenceImpl`

- [PORTABLE gemm ConvReferenceImpl](portable-gemm-operand-bindings-26.md)　`ConvReferenceImpl … GettMainloopParams`

- [PORTABLE mma B2bMmaMultistage::copy_tiles_and_a](portable-mma-operand-bindings.md)　`B2bMmaMultistage::copy_tiles_and_advance_0 … DepthwiseMmaSimtTileIterator`

- [PORTABLE pipeline SM90_Verify_PipelineAsync / Cluste](portable-pipeline-operand-bindings-1.md)　`SM90_Verify_PipelineAsync / Cluster1x1_Stage10 … SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x2_Stage7`

- [PORTABLE pipeline SM90_Verify_PipelineTmaAsync_WS_Pe](portable-pipeline-operand-bindings-2.md)　`SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x4_Stage2 … SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x4_Stage7`

<a id="category-175f8a7c1"></a>

## SM100 输入、累加、布局和寄存器接口

- [SM100 collective CollectiveConv](sm100-collective-operand-bindings-1.md)　`CollectiveConv … CollectiveBuilder`

- [SM100 collective CollectiveBuilder](sm100-collective-operand-bindings-2.md)　`CollectiveBuilder … CollectiveMma`

- [SM100 collective CollectiveMma](sm100-collective-operand-bindings-3.md)　`CollectiveMma … Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`

- [SM100 copy SM100_LOAD_256bit_CACHE_NOALLOCATI](sm100-copy-operand-bindings-1.md)　`SM100_LOAD_256bit_CACHE_NOALLOCATION … SM100_TMEM_LOAD_32dp32b32x`

- [SM100 copy SM100_TMEM_LOAD_32dp32b32x_16b](sm100-copy-operand-bindings-2.md)　`SM100_TMEM_LOAD_32dp32b32x_16b … SM100_TMEM_STORE_32dp32b32x_16b`

- [SM100 copy SM100_TMEM_STORE_32dp32b4x](sm100-copy-operand-bindings-3.md)　`SM100_TMEM_STORE_32dp32b4x … Copy_Traits〈SM100_TMEM_LOAD_16dp64b128x_16b〉`

- [SM100 copy Copy_Traits<SM100_TMEM_LOAD_16dp64](sm100-copy-operand-bindings-4.md)　`Copy_Traits〈SM100_TMEM_LOAD_16dp64b16x〉 … Copy_Traits〈SM100_TMEM_STORE_16dp64b16x〉`

- [SM100 copy Copy_Traits<SM100_TMEM_STORE_16dp6](sm100-copy-operand-bindings-5.md)　`Copy_Traits〈SM100_TMEM_STORE_16dp64b16x_16b〉 … SM100_TMEM_LOAD_16dp256b1x`

- [SM100 copy SM100_TMEM_LOAD_16dp256b1x_16b](sm100-copy-operand-bindings-6.md)　`SM100_TMEM_LOAD_16dp256b1x_16b … SM100_TMEM_STORE_16dp256b16x_16b`

- [SM100 copy SM100_TMEM_STORE_16dp256b1x](sm100-copy-operand-bindings-7.md)　`SM100_TMEM_STORE_16dp256b1x … SM100_UTCCP_4x32dp128bit_2cta`

- [SM100 copy Copy_Traits<SM100_LOAD_256bit_CACH](sm100-copy-operand-bindings-8.md)　`Copy_Traits〈SM100_LOAD_256bit_CACHE_NOALLOCATION〉 … Copy_Traits〈SM100_TMEM_LOAD_32dp32b32x〉`

- [SM100 copy Copy_Traits<SM100_TMEM_LOAD_32dp32](sm100-copy-operand-bindings-9.md)　`Copy_Traits〈SM100_TMEM_LOAD_32dp32b32x_16b〉 … Copy_Traits〈SM100_TMEM_STORE_32dp32b2x_16b〉`

- [SM100 copy Copy_Traits<SM100_TMEM_STORE_32dp3](sm100-copy-operand-bindings-10.md)　`Copy_Traits〈SM100_TMEM_STORE_32dp32b32x〉 … Copy_Traits〈SM100_TMA_STORE_2D_SCATTER4, NumBitsPerTMA, AuxParam`

- [SM100 epilogue ::sm100_dense_compute_tile_shape_o](sm100-epilogue-operand-bindings.md)　`::sm100_dense_compute_tile_shape_or_override … SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_output`

- [SM100 gemm ConvUniversal](sm100-gemm-operand-bindings-1.md)　`ConvUniversal … SM100_TMEM_LOAD_16dp256b1x_16b`

- [SM100 gemm SM100_TMEM_LOAD_16dp256b1x_16b](sm100-gemm-operand-bindings-2.md)　`SM100_TMEM_LOAD_16dp256b1x_16b … SM100_TMEM_LOAD_16dp64b64x`

- [SM100 gemm SM100_TMEM_LOAD_16dp64b64x_16b](sm100-gemm-operand-bindings-3.md)　`SM100_TMEM_LOAD_16dp64b64x_16b … SM100_TMEM_STORE_16dp256b2x`

- [SM100 gemm SM100_TMEM_STORE_16dp256b2x](sm100-gemm-operand-bindings-4.md)　`SM100_TMEM_STORE_16dp256b2x … SM100_TMEM_STORE_16dp64b64x_16b`

- [SM100 gemm SM100_TMEM_STORE_16dp64b8x](sm100-gemm-operand-bindings-5.md)　`SM100_TMEM_STORE_16dp64b8x … SM100_MMA_F16BF16_2x1SM_SS_SCALED`

- [SM100 gemm SM100_MMA_F16BF16_2x1SM_SS_SCALED](sm100-gemm-operand-bindings-6.md)　`SM100_MMA_F16BF16_2x1SM_SS_SCALED … Copy_Traits〈SM100_TMEM_LOAD_16dp128b16x〉`

- [SM100 gemm Copy_Traits<SM100_TMEM_LOAD_16dp12](sm100-gemm-operand-bindings-7.md)　`Copy_Traits〈SM100_TMEM_LOAD_16dp128b16x_16b〉 … Copy_Traits〈SM100_TMEM_LOAD_16dp32b64x〉`

- [SM100 gemm Copy_Traits<SM100_TMEM_LOAD_16dp32](sm100-gemm-operand-bindings-8.md)　`Copy_Traits〈SM100_TMEM_LOAD_16dp32b64x〉 … Copy_Traits〈SM100_TMEM_STORE_16dp128b16x_16b〉`

- [SM100 gemm Copy_Traits<SM100_TMEM_STORE_16dp1](sm100-gemm-operand-bindings-9.md)　`Copy_Traits〈SM100_TMEM_STORE_16dp128b1x〉 … Copy_Traits〈SM100_TMEM_STORE_16dp32b64x_16b〉`

- [SM100 gemm Copy_Traits<SM100_TMEM_STORE_16dp3](sm100-gemm-operand-bindings-10.md)　`Copy_Traits〈SM100_TMEM_STORE_16dp32b64x_16b〉 … Copy_Traits〈SM100_U8x4_STSM_T〉`

- [SM100 gemm Copy_Traits<SM100_U8x8_LDSM_T>](sm100-gemm-operand-bindings-11.md)　`Copy_Traits〈SM100_U8x8_LDSM_T〉 … GemmUniversal`

- [SM100 gemm GemmUniversal](sm100-gemm-operand-bindings-12.md)　`GemmUniversal … SM100_device_conv2d_dgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_t`

- [SM100 gemm SM100_device_conv2d_dgrad_implicit](sm100-gemm-operand-bindings-13.md)　`SM100_device_conv2d_dgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_t … SM100_device_conv2d_dgrad_implicitgemm_f8nhwc_f8nhwc_f8nhwc_tens`

- [SM100 gemm SM100_device_conv2d_dgrad_implicit](sm100-gemm-operand-bindings-14.md)　`SM100_device_conv2d_dgrad_implicitgemm_f8nhwc_f8nhwc_f8nhwc_tens … SM100_device_conv3d_dgrad_implicitgemm_f8ndhwc_f8ndhwc_f16ndhwc_`

- [SM100 gemm SM100_device_conv3d_dgrad_implicit](sm100-gemm-operand-bindings-15.md)　`SM100_device_conv3d_dgrad_implicitgemm_f8ndhwc_f8ndhwc_f16ndhwc_ … SM100_device_conv1d_fprop_implicitgemm_s8nwc_s8nwc_s32nwc_tensor`

- [SM100 gemm SM100_device_conv1d_fprop_implicit](sm100-gemm-operand-bindings-16.md)　`SM100_device_conv1d_fprop_implicitgemm_s8nwc_s8nwc_s32nwc_tensor … SM100_device_conv2d_fprop_implicitgemm_s8nhwc_s8nhwc_s32nhwc_ten`

- [SM100 gemm SM100_device_conv2d_fprop_implicit](sm100-gemm-operand-bindings-17.md)　`SM100_device_conv2d_fprop_implicitgemm_s8nhwc_s8nhwc_s32nhwc_ten … SM100_device_conv3d_fprop_implicitgemm_f16ndhwc_f16ndhwc_f32ndhw`

- [SM100 gemm SM100_device_conv3d_fprop_implicit](sm100-gemm-operand-bindings-18.md)　`SM100_device_conv3d_fprop_implicitgemm_f16ndhwc_f16ndhwc_f32ndhw … SM100_device_conv1d_wgrad_implicitgemm_f16nwc_f16nwc_f16nwc_tens`

- [SM100 gemm SM100_device_conv1d_wgrad_implicit](sm100-gemm-operand-bindings-19.md)　`SM100_device_conv1d_wgrad_implicitgemm_f16nwc_f16nwc_f16nwc_tens … SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhw`

- [SM100 gemm SM100_device_conv3d_wgrad_implicit](sm100-gemm-operand-bindings-20.md)　`SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhw … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-21.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m3_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-22.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-23.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-24.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-25.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-26.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-27.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 gemm cutlass3x_sm100_bssptensorop_bsspg](sm100-gemm-operand-bindings-28.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_ … SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe2m1t_void_f16t_bstensor`

- [SM100 gemm SM100Only_Device_Gemm_ue8m0xe2m1n_](sm100-gemm-operand-bindings-29.md)　`SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe2m1t_void_f16t_bstensor … SM100Only_Device_Gemm_ue8m0xe3m2t_ue8m0xe3m1n_f16_f16t_bstensoro`

- [SM100 gemm SM100Only_Device_Gemm_ue8m0xe2m3n_](sm100-gemm-operand-bindings-30.md)　`SM100Only_Device_Gemm_ue8m0xe2m3n_ue8m0xe2m3t_void_bf16t_bstenso … SM100Only_Device_Gemm_ue8m0xe5m2t_ue8m0xe2m3n_f16_f8t_bstensorop`

- [SM100 gemm SM100Only_Device_Gemm_ue8m0xe5m2t_](sm100-gemm-operand-bindings-31.md)　`SM100Only_Device_Gemm_ue8m0xe5m2t_ue8m0xe2m3n_f16_f8t_bstensorop … SM100Only_Device_Gemm_f16n_f16t_f16t_tensor_op_1sm_f32_group / 6`

- [SM100 gemm SM100Only_Device_Gemm_f16t_f16n_f1](sm100-gemm-operand-bindings-32.md)　`SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 1 … SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_ptr_array /`

- [SM100 gemm SM100Only_Device_Gemm_f32t_f32n_f3](sm100-gemm-operand-bindings-33.md)　`SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_ptr_array / … SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_2sm_f32_ptr_array /`

- [SM100 gemm SM100_Device_Gemm_e2m3t_e2m3n_f32n](sm100-gemm-operand-bindings-34.md)　`SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_2sm_f32_ptr_array /  … SM100_Device_Gemm_s8t_s8n_s8n_tensorop_2cta_s32_ptr_array / 128x`

- [SM100 gemm SM100_Device_Gemm_s8t_s8n_s8n_tens](sm100-gemm-operand-bindings-35.md)　`SM100_Device_Gemm_s8t_s8n_s8n_tensorop_2cta_s32_ptr_array / 128x … cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_f16_e4m3_128x128`

- [SM100 gemm cutlass3x_sm100_sptensorop_spgemm_](sm100-gemm-operand-bindings-36.md)　`cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_f16_e4m3_128x128 … cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_256x128x`

- [SM100 gemm cutlass3x_sm100_sptensorop_spgemm_](sm100-gemm-operand-bindings-37.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_256x256x … SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_gelu /`

- [SM100 gemm SM100_Device_Gemm_e4m3t_e4m3n_e4m3](sm100-gemm-operand-bindings-38.md)　`SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_gelu_a … SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x`

- [SM100 gemm SM100Only_Device_Gemm_e4m3t_e4m3n_](sm100-gemm-operand-bindings-39.md)　`SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x … SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x`

- [SM100 gemm SM100Only_Device_Gemm_e2m1t_e2m1n_](sm100-gemm-operand-bindings-40.md)　`SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x … SM100Only_Device_Gemm_e3m2t_e4m3n_void_f32n_tensor_op_f32 / 128x`

- [SM100 gemm SM100Only_Device_Gemm_e3m2t_e4m3n_](sm100-gemm-operand-bindings-41.md)　`SM100Only_Device_Gemm_e3m2t_e4m3n_void_f32n_tensor_op_f32 / 64x1 … SM100_Structured_Sparse_Gemm_Compressor_Device / f32_n`

- [SM100 gemm SM100_Structured_Sparse_Gemm_Compr](sm100-gemm-operand-bindings-42.md)　`SM100_Structured_Sparse_Gemm_Compressor_Device / f32_n … SM100_Structured_Sparse_Gemm_Compressor_Device / f8_t`

- [SM100 mma SM100_MMA_F16BF16_2x1SM_SS](sm100-mma-operand-bindings-1.md)　`SM100_MMA_F16BF16_2x1SM_SS … SM100_MMA_F8F6F4_2x1SM_TS`

- [SM100 mma SM100_MMA_F8F6F4_2x1SM_TS](sm100-mma-operand-bindings-2.md)　`SM100_MMA_F8F6F4_2x1SM_TS … Mma〈gemm::GemmShape〈2, 1, 1〉, 1, float, LayoutA, float, LayoutB,`

<a id="category-8d40937b8"></a>

## SM103 输入、累加、布局和寄存器接口

- [SM103 collective CollectiveBuilder](sm103-collective-operand-bindings.md)　`CollectiveBuilder … CollectiveMma`

- [SM103 gemm GemmUniversal](sm103-gemm-operand-bindings.md)　`GemmUniversal … SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_arr`

<a id="category-d01936de9"></a>

## SM120 输入、累加、布局和寄存器接口

- [SM120 collective CollectiveBuilder](sm120-collective-operand-bindings.md)　`CollectiveBuilder … CollectiveMma`

- [SM120 epilogue ::sm120_get_tma_dispatch_policy](sm120-epilogue-operand-bindings.md)　`::sm120_get_tma_dispatch_policy … kernel_6`

- [SM120 gemm GemmUniversal](sm120-gemm-operand-bindings-1.md)　`GemmUniversal … SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_g`

- [SM120 gemm SM120_Device_Gemm_e2m1t_e2m1n_e2m1](sm120-gemm-operand-bindings-2.md)　`SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_g … SM120_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_f32_group_pingpong /`

- [SM120 gemm SM120_Device_Gemm_e4m3t_e5m2n_f32t](sm120-gemm-operand-bindings-3.md)　`SM120_Device_Gemm_e4m3t_e5m2n_f32t_tensorop_f32_group_pingpong /`

- [SM120 mma SM120_16x8x32_TN](sm120-mma-operand-bindings.md)　`SM120_16x8x32_TN … MMA_Traits`

<a id="category-af4ac366c"></a>

## SM50 输入、累加、布局和寄存器接口

- [SM50 copy SM50_Shuffle_U32_2x2Trans_XOR1](sm50-copy-operand-bindings.md)　`SM50_Shuffle_U32_2x2Trans_XOR1 … Copy_Traits〈SM50_Shuffle_U32_2x2Trans_XOR4〉`

- [SM50 gemm Mma](sm50-gemm-operand-bindings-1.md)　`Mma … simt_hgemm_tn_sm50`

- [SM50 gemm simt_hgemm_tt_sm50](sm50-gemm-operand-bindings-2.md)　`simt_hgemm_tt_sm50 … simt_zgemm_tt_sm50`

- [SM50 mma Mma](sm50-mma-operand-bindings.md)　`Mma … Mma〈gemm::GemmShape〈1, 1, 1〉, 1, int, LayoutA, int, LayoutB, int`

<a id="category-b1080d8c2"></a>

## SM60 输入、累加、布局和寄存器接口

- [SM60 conv depthwise_conv2d_fprop_direct_conv](sm60-conv-operand-bindings.md)　`depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_ … depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc`

- [SM60 epilogue SM60_Epilogue_threadblock_epilogue](sm60-epilogue-operand-bindings.md)　`SM60_Epilogue_threadblock_epilogue / simt_f16_128x128_64x64x8 … SM60_Epilogue_threadblock_epilogue / simt_f16_64x64_64x64x8`

- [SM60 gemm Mma](sm60-gemm-operand-bindings.md)　`Mma … depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_sim`

- [SM60 mma Mma](sm60-mma-operand-bindings.md)　`Mma … Mma〈 gemm::GemmShape〈2,1,1〉, 1, half_t, LayoutA, half_t, LayoutB`

<a id="category-52510397f"></a>

## SM61 输入、累加、布局和寄存器接口

- [SM61 epilogue SM61_Epilogue_threadblock_epilogue](sm61-epilogue-operand-bindings.md)　`SM61_Epilogue_threadblock_epilogue / simt_f32_i32_128x128_32x64x … SM61_Epilogue_threadblock_epilogue / simt_i8_i32_64x128_32x64x8`

- [SM61 gemm SM61_DP2A](sm61-gemm-operand-bindings.md)　`SM61_DP2A … SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k / 32x64x128_32x32`

- [SM61 mma SM61_DP2A](sm61-mma-operand-bindings.md)　`SM61_DP2A … Mma〈 gemm::GemmShape〈1,1,4〉, 1, int8_t, LayoutA, int8_t, LayoutB`

<a id="category-94e9adf3e"></a>

## SM70 输入、累加、布局和寄存器接口

- [SM70 collective CollectiveMma](sm70-collective-operand-bindings.md)　`CollectiveMma`

- [SM70 conv ::Conv2dFpropSM70TestResidualBlock](sm70-conv-operand-bindings.md)　`::Conv2dFpropSM70TestResidualBlock`

- [SM70 epilogue Epilogue](sm70-epilogue-operand-bindings.md)　`Epilogue … SM70_Epilogue_threadblock_epilogue / f32_wmma_tensor_op_64x64_64`

- [SM70 gemm SM70_8x8x4_F16F16F16F16_NN](sm70-gemm-operand-bindings-1.md)　`SM70_8x8x4_F16F16F16F16_NN … RowMajorVoltaTensorOpMultiplicandCongruous`

- [SM70 gemm RowMajorVoltaTensorOpMultiplicandC](sm70-gemm-operand-bindings-2.md)　`RowMajorVoltaTensorOpMultiplicandCrosswise … SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_6`

- [SM70 gemm SM70_Device_Gemm_f16n_f16n_f16t_wm](sm70-gemm-operand-bindings-3.md)　`SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_32 … SM70_Device_Gemm_f16n_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_`

- [SM70 gemm SM70_Device_Gemm_f16n_f16t_f16t_wm](sm70-gemm-operand-bindings-4.md)　`SM70_Device_Gemm_f16n_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_ … SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 /`

- [SM70 gemm SM70_Device_Gemm_f16t_f16n_f16n_wm](sm70-gemm-operand-bindings-5.md)　`SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_ … SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_3`

- [SM70 gemm SM70_Device_Gemm_f16t_f16n_f16t_wm](sm70-gemm-operand-bindings-6.md)　`SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_3 … SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_`

- [SM70 gemm SM70_Device_Gemm_f16t_f16t_f16t_wm](sm70-gemm-operand-bindings-7.md)　`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_ … SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_64`

- [SM70 gemm SM70_Device_Gemm_f16t_f16t_f32t_wm](sm70-gemm-operand-bindings-8.md)　`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_64 … SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32 / multicta_`

- [SM70 gemm SM70_gemm_threadblock_wmma_tensor_](sm70-gemm-operand-bindings-9.md)　`SM70_gemm_threadblock_wmma_tensor_op_row_row_col_f16 / 64x64x32_ … SM70_warp_wmma_row_col_row_f32 / 32x8x16_32x8x16_32x8x16`

- [SM70 gemm SM70_warp_wmma_row_col_row_f32 / 3](sm70-gemm-operand-bindings-10.md)　`SM70_warp_wmma_row_col_row_f32 / 32x8x16_32x8x16_32x8x16 … SM70_warp_wmma_row_row_row_f16 / 16x16x16_16x16x16_16x16x16`

- [SM70 mma SM70_8x8x4_F16F16F16F16_NN](sm70-mma-operand-bindings.md)　`SM70_8x8x4_F16F16F16F16_NN … Wmma`

<a id="category-6b9376d68"></a>

## SM72 输入、累加、布局和寄存器接口

- [SM72 gemm Wmma](sm72-gemm-operand-bindings.md)　`Wmma … SM75_warp_wmma_row_col_u8 / 8x32x16_8x32x16_8x32x16`

- [SM72 mma Wmma](sm72-mma-operand-bindings.md)　`Wmma`

<a id="category-165a204da"></a>

## SM75 输入、累加、布局和寄存器接口

- [SM75 conv ::run_fused_conv2d_fprop_optimized](sm75-conv-operand-bindings.md)　`::run_fused_conv2d_fprop_optimized_f16_sm75_rf_res … conv2d_fprop_with_reduction_sm75`

- [SM75 copy SM75_U16x2_LDSM_T](sm75-copy-operand-bindings.md)　`SM75_U16x2_LDSM_T … Copy_Traits〈SM75_U32x4_LDSM_N〉`

- [SM75 gemm SM75_U16x2_LDSM_T](sm75-gemm-operand-bindings-1.md)　`SM75_U16x2_LDSM_T … Copy_Traits〈SM75_U32x1_LDSM_N〉`

- [SM75 gemm Copy_Traits<SM75_U32x1_MOVM_T>](sm75-gemm-operand-bindings-2.md)　`Copy_Traits〈SM75_U32x1_MOVM_T〉 … SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x256x512_64x64x`

- [SM75 gemm SM75_Device_Gemm_b1t_b1n_s32t_tens](sm75-gemm-operand-bindings-3.md)　`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x64x512_64x32x5 … SM75_Device_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x128x32_32x64x`

- [SM75 gemm SM75_Device_Gemm_f16n_f16n_f32t_te](sm75-gemm-operand-bindings-4.md)　`SM75_Device_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x128x32_32x64x … SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_16x32x3`

- [SM75 gemm SM75_Device_Gemm_f16t_f16n_f16t_te](sm75-gemm-operand-bindings-5.md)　`SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_32x16x3 … SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x128_64x64x`

- [SM75 gemm SM75_Device_Gemm_s4t_s4n_s32t_tens](sm75-gemm-operand-bindings-6.md)　`SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x128_64x64x … SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x128x64_64x64x64`

- [SM75 gemm SM75_Device_Gemm_s8n_s8t_s8n_tenso](sm75-gemm-operand-bindings-7.md)　`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x256x64_64x64x64 … SM75_Device_GemmSplitKParallel_f16n_f16t_f32n_tensor_op_f32 / 64`

- [SM75 gemm SM75_Device_GemmSplitKParallel_f16](sm75-gemm-operand-bindings-8.md)　`SM75_Device_GemmSplitKParallel_f16n_f16t_f32t_tensor_op_f32 / 64 … SM75_gemm_threadblock_crosswise / tensor_op_32x32x32_16x16x32_16`

- [SM75 gemm SM75_gemm_threadblock_crosswise /](sm75-gemm-operand-bindings-9.md)　`SM75_gemm_threadblock_crosswise / tensor_op_32x32x32_16x16x32_16 … SM75_gemm_threadblock_wmma_tensor_op_col_row_row_s8 / 64x64x32_6`

- [SM75 gemm SM75_gemm_threadblock_wmma_tensor_](sm75-gemm-operand-bindings-10.md)　`SM75_gemm_threadblock_wmma_tensor_op_col_row_row_s8 / 64x64x64_6 … SM75_warp_gemm_tensor_op_crosswise_i4 / 128x128x128_64x32x128_8x`

- [SM75 gemm SM75_warp_gemm_tensor_op_crosswise](sm75-gemm-operand-bindings-11.md)　`SM75_warp_gemm_tensor_op_crosswise_i4 / 128x128x128_64x32x128_8x … SM75_warp_wmma_row_col_s4 / 64x64x64_8x8x64_8x8x32`

- [SM75 mma SM75_16x8x8_F32F16F16F32_TN](sm75-mma-operand-bindings.md)　`SM75_16x8x8_F32F16F16F32_TN … Wmma`

<a id="category-dee710a99"></a>

## SM80 输入、累加、布局和寄存器接口

- [SM80 collective CollectiveMma](sm80-collective-operand-bindings.md)　`CollectiveMma`

- [SM80 conv ::run_fused_conv2d_fprop_optimized](sm80-conv-operand-bindings.md)　`::run_fused_conv2d_fprop_optimized_f16_sm80_rf_res … deconv3d_with_broadcast_simt_sm80`

- [SM80 copy SM80_CP_ASYNC_CACHEALWAYS](sm80-copy-operand-bindings.md)　`SM80_CP_ASYNC_CACHEALWAYS … Copy_Traits〈SM80_CP_ASYNC_CACHEGLOBAL_ZFILL〈S,D〉〉`

- [SM80 gemm SM80_CP_ASYNC_CACHEALWAYS](sm80-gemm-operand-bindings-1.md)　`SM80_CP_ASYNC_CACHEALWAYS … DefaultSparseMmaCore`

- [SM80 gemm DefaultMultistageMmaComplexCore](sm80-gemm-operand-bindings-2.md)　`DefaultMultistageMmaComplexCore … SM80_16x8x32_S32S4S4S32_TN_SATURATE`

- [SM80 gemm SM80_16x8x32_S32S4U4S32_TN](sm80-gemm-operand-bindings-3.md)　`SM80_16x8x32_S32S4U4S32_TN … ::add_pointer_offset`

- [SM80 gemm MmaTensorOpMultiplicandTileIterato](sm80-gemm-operand-bindings-4.md)　`MmaTensorOpMultiplicandTileIterator … conv3d_dgrad_implicit_gemm_f32ndhwc_f32ndhwc_f32ndhwc_simt_f32_s`

- [SM80 gemm conv3d_dgrad_implicit_gemm_tf32ndh](sm80-gemm-operand-bindings-5.md)　`conv3d_dgrad_implicit_gemm_tf32ndhwc_tf32ndhwc_f32ndhwc_tensor_o … SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x1024_64x64x`

- [SM80 gemm SM80_Device_Gemm_b1t_b1n_s32n_tens](sm80-gemm-operand-bindings-6.md)　`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x1024_64x64x … SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x256x32_64x`

- [SM80 gemm SM80_Device_Gemm_bf16t_bf16t_bf16t](sm80-gemm-operand-bindings-7.md)　`SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x256x64_64x … SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f`

- [SM80 gemm SM80_Device_GemmUniversal_DirectSt](sm80-gemm-operand-bindings-8.md)　`SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f … SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32 / 256x64x32_64x64x`

- [SM80 gemm SM80_Device_Gemm_f16n_f16n_f32n_te](sm80-gemm-operand-bindings-9.md)　`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32 / 256x64x64_64x64x … SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x128x1`

- [SM80 gemm SM80_Device_Sparse_Gemm_f16n_f16t_](sm80-gemm-operand-bindings-10.md)　`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x128x1 … SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x16x64`

- [SM80 gemm SM80_Device_Sparse_Gemm_f16n_f16t_](sm80-gemm-operand-bindings-11.md)　`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x32x64 … SM80_Device_Sparse_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x64_`

- [SM80 gemm SM80_Device_Sparse_Gemm_f16t_f16n_](sm80-gemm-operand-bindings-12.md)　`SM80_Device_Sparse_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x64_ … SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x64x32_64x64x`

- [SM80 gemm SM80_Device_Gemm_f16t_f16n_f32t_te](sm80-gemm-operand-bindings-13.md)　`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x64x64_64x64x … SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x128x64_32x64x`

- [SM80 gemm SM80_Device_Gemm_f16t_f16t_f32n_te](sm80-gemm-operand-bindings-14.md)　`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x128x64_32x64x … SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x64x32`

- [SM80 gemm SM80_Device_Sparse_Gemm_f32n_f32n_](sm80-gemm-operand-bindings-15.md)　`SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x64x64 … SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x128x3`

- [SM80 gemm SM80_Device_Sparse_Gemm_f32t_f32t_](sm80-gemm-operand-bindings-16.md)　`SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x128x3 … SM80_Device_GemmGrouped_f16n_f16t_f32t_tensor_op_f32 / 128x128x3`

- [SM80 gemm SM80_Device_GemmGrouped_f16t_f16n_](sm80-gemm-operand-bindings-17.md)　`SM80_Device_GemmGrouped_f16t_f16n_f32n_tensor_op_f32 / 128x64x32 … SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 16x128x512_`

- [SM80 gemm SM80_Device_Sparse_Gemm_s4t_s4n_s3](sm80-gemm-operand-bindings-18.md)　`SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 16x128x512_ … SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x64x64_32x32x64`

- [SM80 gemm SM80_Device_Gemm_s8t_s8n_f16t_tens](sm80-gemm-operand-bindings-19.md)　`SM80_Device_Gemm_s8t_s8n_f16t_tensor_op_s32 / 128x128x64_64x64x6 … SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x128_3`

- [SM80 gemm SM80_Device_Sparse_Gemm_s8t_s8n_s3](sm80-gemm-operand-bindings-20.md)　`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x128_3 … SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x64x32_64x3`

- [SM80 gemm SM80_Device_Gemm_tf32n_tf32n_f32t_](sm80-gemm-operand-bindings-21.md)　`SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x128x16_64x … SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x128x32_32x6`

- [SM80 gemm SM80_Device_Gemm_tf32t_tf32n_f32t_](sm80-gemm-operand-bindings-22.md)　`SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x128x32_32x6 … SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64 / 64x6`

- [SM80 gemm SM80_Device_GemmUniversal_cf64n_cf](sm80-gemm-operand-bindings-23.md)　`SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64 / 64x6 … SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_fast_f32 / 32x32x16_`

- [SM80 gemm SM80_Device_Hemm_cf32h_cf32n_ls_l_](sm80-gemm-operand-bindings-24.md)　`SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_fast_f32 / 32x32x16_ … SM80_Device_Her2k_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x1`

- [SM80 gemm SM80_Device_Herk_cf32h_cf32n_l_ten](sm80-gemm-operand-bindings-25.md)　`SM80_Device_Herk_cf32h_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16 … SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x64x8_32x64x1`

- [SM80 gemm SM80_Device_Gemm_f32n_f32t_f32t_si](sm80-gemm-operand-bindings-26.md)　`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x64x8_32x64x1 … SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4`

- [SM80 gemm SM80_Device_Symm_f32n_f32n_ls_l_te](sm80-gemm-operand-bindings-27.md)　`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 … SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 128x64x16_64x32x`

- [SM80 gemm SM80_Device_Symm_f64t_f64n_ls_l_te](sm80-gemm-operand-bindings-28.md)　`SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 128x64x16_64x32x … SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 12`

- [SM80 gemm SM80_Device_Symm_f32t_f32t_ls_u_te](sm80-gemm-operand-bindings-29.md)　`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 12 … SM80_Device_Syr2kGrouped_f64n_f64n_l_tensor_op_f64 / 128x64x16_6`

- [SM80 gemm SM80_Device_Syr2kGrouped_f64n_f64n](sm80-gemm-operand-bindings-30.md)　`SM80_Device_Syr2kGrouped_f64n_f64n_l_tensor_op_f64 / 128x64x16_6 … SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`

- [SM80 gemm SM80_Device_Syr2k_f64t_f64n_u_tens](sm80-gemm-operand-bindings-31.md)　`SM80_Device_Syr2k_f64t_f64n_u_tensor_op_f64 / 32x32x16_16x16x16 … SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 256x64x32_64x6`

- [SM80 gemm SM80_Device_Syrk_f32n_f32t_u_tenso](sm80-gemm-operand-bindings-32.md)　`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 256x64x32_64x6 … SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 128x128x32_64x64x3`

- [SM80 gemm SM80_Device_Syrk_tf32n_f32t_u_tens](sm80-gemm-operand-bindings-33.md)　`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 128x256x32_64x64x3 … SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_un_tensor_op_f64 / 32x32`

- [SM80 gemm SM80_Device_Trmm_cf64n_cf64n_cf64t](sm80-gemm-operand-bindings-34.md)　`SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_un_tensor_op_f64 / 32x32 … SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 128x128x`

- [SM80 gemm SM80_Device_Trmm_f64n_f64n_f64t_ls](sm80-gemm-operand-bindings-35.md)　`SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 128x64x1 … SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x128x1`

- [SM80 gemm SM80_Device_Trmm_f64t_f64t_f64n_rs](sm80-gemm-operand-bindings-36.md)　`SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x128x1 … SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_un_tensor_op_f32_align1_a`

- [SM80 gemm SM80_gemm_threadblock_congruous /](sm80-gemm-operand-bindings-37.md)　`SM80_gemm_threadblock_congruous / tensor_op_128x128x16_64x64x16_ … SM80_warp_gemm_gaussian_complex_tensor_op / 16x16x4_8x8x4_tn`

- [SM80 gemm SM80_warp_gemm_gaussian_complex_te](sm80-gemm-operand-bindings-38.md)　`SM80_warp_gemm_gaussian_complex_tensor_op / 16x16x4_8x8x4_tn … SM80_warp_gemm_tensor_op_congruous_tf32 / 128x128x32_32x32x32_16`

- [SM80 gemm SM80_warp_gemm_tensor_op_congruous](sm80-gemm-operand-bindings-39.md)　`SM80_warp_gemm_tensor_op_congruous_tf32 / 128x128x32_64x64x32_16 … SM80_warp_gemm_tensor_op_crosswise_tf32 / 128x128x16_32x32x16_16`

- [SM80 gemm SM80_warp_gemm_tensor_op_crosswise](sm80-gemm-operand-bindings-40.md)　`SM80_warp_gemm_tensor_op_crosswise_tf32 / 128x128x16_32x32x16_16 … SM80_warp_gemm_sparse_tensor_op_congruous_tf32 / 128x128x32_64x6`

- [SM80 gemm SM80_warp_gemm_sparse_tensor_op_co](sm80-gemm-operand-bindings-41.md)　`SM80_warp_gemm_sparse_tensor_op_congruous_tf32 / 128x64x64_64x32 … SM80_warp_gemm_sparse_tensor_op_crosswise_tf32 / 64x32x64_32x16x`

- [SM80 gemm SM80_warp_gemm_sparse_tensor_op_cr](sm80-gemm-operand-bindings-42.md)　`SM80_warp_gemm_sparse_tensor_op_crosswise_tf32 / 64x32x64_32x16x … SM80_warp_gemm_sparse_tensor_op_crosswise_tf32 / 64x64x64_32x32x`

- [SM80 mma MMA_Traits](sm80-mma-operand-bindings.md)　`MMA_Traits … SparseMma`

<a id="category-ea1f2122a"></a>

## SM89 输入、累加、布局和寄存器接口

- [SM89 gemm AdaBlockwiseGemmKernel](sm89-gemm-operand-bindings-1.md)　`AdaBlockwiseGemmKernel … SM89_Device_Gemm_fe4m3t_fe4m3n_fe4m3t_tensor_op_f32 / identity_f`

- [SM89 gemm SM89_Device_Gemm_fe4m3t_fe4m3n_fe4](sm89-gemm-operand-bindings-2.md)　`SM89_Device_Gemm_fe4m3t_fe4m3n_fe4m3t_tensor_op_f32 / identity_n … SM89_Device_Sparse_Gemm_fe5m2t_fe5m2n_fe5m2t_tensor_op_f32 / ide`

- [SM89 mma SM89_16x8x32_F16E4M3E4M3F16_TN](sm89-mma-operand-bindings.md)　`SM89_16x8x32_F16E4M3E4M3F16_TN … SparseMma`

<a id="category-28819e579"></a>

## SM90 输入、累加、布局和寄存器接口

- [SM90 collective ::is_use_rmem_A](sm90-collective-operand-bindings-1.md)　`::is_use_rmem_A … CollectiveMma`

- [SM90 collective CollectiveMma](sm90-collective-operand-bindings-2.md)　`CollectiveMma`

- [SM90 copy Copy_Traits<SM90_BULK_COPY_AUTO, O](sm90-copy-operand-bindings-1.md)　`Copy_Traits〈SM90_BULK_COPY_AUTO, OpArgs...〉 … Copy_Traits〈SM90_TMA_STORE_PTR, NumBitsPerTMA〉`

- [SM90 copy Copy_Traits<SM90_TMA_STORE_PTR, Nu](sm90-copy-operand-bindings-2.md)　`Copy_Traits〈SM90_TMA_STORE_PTR, NumBitsPerTMA〉`

- [SM90 epilogue AuxLoadDescriptor](sm90-epilogue-operand-bindings.md)　`AuxLoadDescriptor … ProducerLoadArgs::Sm90TopologicalVisitor::ConsumerStoreCallbacks`

- [SM90 gemm SM90_U16x2_STSM_T](sm90-gemm-operand-bindings-1.md)　`SM90_U16x2_STSM_T … SM90_64x16x32_S32S8S8_RS_TN`

- [SM90 gemm SM90_64x16x32_S32S8S8_RS_TN_SATURA](sm90-gemm-operand-bindings-2.md)　`SM90_64x16x32_S32S8S8_RS_TN_SATURATE … SM90_64x256x32_F32E4M3E5M2_SS_TN`

- [SM90 gemm SM90_64x256x32_F32E5M2E4M3_RS_TN](sm90-gemm-operand-bindings-3.md)　`SM90_64x256x32_F32E5M2E4M3_RS_TN … SM90_64x64x32_F16E5M2E5M2_RS_TN`

- [SM90 gemm SM90_64x64x32_F16E5M2E5M2_SS_TN](sm90-gemm-operand-bindings-4.md)　`SM90_64x64x32_F16E5M2E5M2_SS_TN … SM90_64x96x32_F16E4M3E4M3_SS_TN`

- [SM90 gemm SM90_64x96x32_F16E4M3E5M2_RS_TN](sm90-gemm-operand-bindings-5.md)　`SM90_64x96x32_F16E4M3E5M2_RS_TN … GemmUniversal`

- [SM90 gemm GemmUniversal](sm90-gemm-operand-bindings-6.md)　`GemmUniversal … MMA_64x16x32_F32E5M2E5M2_SS_TN`

- [SM90 gemm MMA_64x16x32_S32S8S8_RS_TN](sm90-gemm-operand-bindings-7.md)　`MMA_64x16x32_S32S8S8_RS_TN … MMA_64x256x32_F32E4M3E5M2_RS_TN`

- [SM90 gemm MMA_64x256x32_F32E4M3E5M2_SS_TN](sm90-gemm-operand-bindings-8.md)　`MMA_64x256x32_F32E4M3E5M2_SS_TN … MMA_64x64x32_F16E5M2E4M3_SS_TN`

- [SM90 gemm MMA_64x64x32_F16E5M2E5M2_RS_TN](sm90-gemm-operand-bindings-9.md)　`MMA_64x64x32_F16E5M2E5M2_RS_TN … MMA_64x96x32_F16E4M3E4M3_RS_TN`

- [SM90 gemm MMA_64x96x32_F16E4M3E4M3_SS_TN](sm90-gemm-operand-bindings-10.md)　`MMA_64x96x32_F16E4M3E4M3_SS_TN … MMA_64x112x32_F32E4M3E5M2_SS_TN`

- [SM90 gemm MMA_64x112x32_F32E5M2E4M3_RS_TN](sm90-gemm-operand-bindings-11.md)　`MMA_64x112x32_F32E5M2E4M3_RS_TN … MMA_64x144x16_F32F16F16_RS`

- [SM90 gemm MMA_64x144x16_F32F16F16_SS](sm90-gemm-operand-bindings-12.md)　`MMA_64x144x16_F32F16F16_SS … MMA_64x160x32_F32E4M3E4M3_SS_TN`

- [SM90 gemm MMA_64x160x32_F32E4M3E5M2_RS_TN](sm90-gemm-operand-bindings-13.md)　`MMA_64x160x32_F32E4M3E5M2_RS_TN … MMA_64x176x32_S32S8U8_RS_TN`

- [SM90 gemm MMA_64x176x32_S32S8U8_RS_TN_SATURA](sm90-gemm-operand-bindings-14.md)　`MMA_64x176x32_S32S8U8_RS_TN_SATURATE … MMA_64x208x32_F16E5M2E5M2_SS_TN`

- [SM90 gemm MMA_64x208x32_F32E4M3E4M3_RS_TN](sm90-gemm-operand-bindings-15.md)　`MMA_64x208x32_F32E4M3E4M3_RS_TN … MMA_64x224x32_S32S8S8_SS_TN`

- [SM90 gemm MMA_64x224x32_S32S8S8_SS_TN_SATURA](sm90-gemm-operand-bindings-16.md)　`MMA_64x224x32_S32S8S8_SS_TN_SATURATE … MMA_64x240x32_S32U8U8_RS_TN_SATURATE`

- [SM90 gemm MMA_64x240x32_S32U8U8_SS_TN](sm90-gemm-operand-bindings-17.md)　`MMA_64x240x32_S32U8U8_SS_TN … MMA_64x40x32_F16E4M3E4M3_RS_TN`

- [SM90 gemm MMA_64x40x32_F16E4M3E4M3_SS_TN](sm90-gemm-operand-bindings-18.md)　`MMA_64x40x32_F16E4M3E4M3_SS_TN … MMA_64x56x32_F32E4M3E5M2_SS_TN`

- [SM90 gemm MMA_64x56x32_F32E5M2E4M3_RS_TN](sm90-gemm-operand-bindings-19.md)　`MMA_64x56x32_F32E5M2E4M3_RS_TN … MMA_64x88x16_F32F16F16_RS`

- [SM90 gemm MMA_64x88x16_F32F16F16_SS](sm90-gemm-operand-bindings-20.md)　`MMA_64x88x16_F32F16F16_SS … GMMA_64x128x64_S32S8S8_SS_TN_SATURATE`

- [SM90 gemm GMMA_64x128x64_S32S8U8_RS_TN](sm90-gemm-operand-bindings-21.md)　`GMMA_64x128x64_S32S8U8_RS_TN … GMMA_64x16x64_S32S8S8_RS_TN_SATURATE`

- [SM90 gemm GMMA_64x16x64_S32S8S8_RS_TN_SATURA](sm90-gemm-operand-bindings-22.md)　`GMMA_64x16x64_S32S8S8_RS_TN_SATURATE … GMMA_64x192x64_F32E5M2E5M2_RS_TN`

- [SM90 gemm GMMA_64x192x64_F32E5M2E5M2_SS_TN](sm90-gemm-operand-bindings-23.md)　`GMMA_64x192x64_F32E5M2E5M2_SS_TN … GMMA_64x256x64_F32E5M2E4M3_RS_TN`

- [SM90 gemm GMMA_64x256x64_F32E5M2E4M3_RS_TN](sm90-gemm-operand-bindings-24.md)　`GMMA_64x256x64_F32E5M2E4M3_RS_TN … GMMA_64x32x64_F32E4M3E4M3_SS_TN`

- [SM90 gemm GMMA_64x32x64_F32E4M3E5M2_RS_TN](sm90-gemm-operand-bindings-25.md)　`GMMA_64x32x64_F32E4M3E5M2_RS_TN … GMMA_64x64x64_F16E5M2E5M2_SS_TN`

- [SM90 gemm GMMA_64x64x64_F16E5M2E5M2_SS_TN](sm90-gemm-operand-bindings-26.md)　`GMMA_64x64x64_F16E5M2E5M2_SS_TN … GMMA_64x8x64_F16E5M2E4M3_RS_TN`

- [SM90 gemm GMMA_64x8x64_F16E5M2E4M3_SS_TN](sm90-gemm-operand-bindings-27.md)　`GMMA_64x8x64_F16E5M2E4M3_SS_TN … GMMA_64x96x64_F16E4M3E5M2_RS_TN`

- [SM90 gemm GMMA_64x96x64_F16E4M3E5M2_RS_TN](sm90-gemm-operand-bindings-28.md)　`GMMA_64x96x64_F16E4M3E5M2_RS_TN … GMMA_64x104x64_F16E5M2E5M2_SS_TN`

- [SM90 gemm GMMA_64x104x64_F32E4M3E4M3_RS_TN](sm90-gemm-operand-bindings-29.md)　`GMMA_64x104x64_F32E4M3E4M3_RS_TN … GMMA_64x136x32_F16F16F16_RS`

- [SM90 gemm GMMA_64x136x32_F16F16F16_SS](sm90-gemm-operand-bindings-30.md)　`GMMA_64x136x32_F16F16F16_SS … GMMA_64x152x64_F16E5M2E4M3_SS_TN`

- [SM90 gemm GMMA_64x152x64_F16E5M2E5M2_RS_TN](sm90-gemm-operand-bindings-31.md)　`GMMA_64x152x64_F16E5M2E5M2_RS_TN … GMMA_64x176x16_F32TF32TF32_RS_TN`

- [SM90 gemm GMMA_64x176x16_F32TF32TF32_SS_TN](sm90-gemm-operand-bindings-32.md)　`GMMA_64x176x16_F32TF32TF32_SS_TN … GMMA_64x200x64_F16E4M3E5M2_SS_TN`

- [SM90 gemm GMMA_64x200x64_F16E5M2E4M3_RS_TN](sm90-gemm-operand-bindings-33.md)　`GMMA_64x200x64_F16E5M2E4M3_RS_TN … GMMA_64x216x64_F32E5M2E5M2_RS_TN`

- [SM90 gemm GMMA_64x216x64_F32E5M2E5M2_SS_TN](sm90-gemm-operand-bindings-34.md)　`GMMA_64x216x64_F32E5M2E5M2_SS_TN … GMMA_64x240x64_F16E4M3E4M3_SS_TN`

- [SM90 gemm GMMA_64x240x64_F16E4M3E5M2_RS_TN](sm90-gemm-operand-bindings-35.md)　`GMMA_64x240x64_F16E4M3E5M2_RS_TN … GMMA_64x24x64_F32E5M2E4M3_RS_TN`

- [SM90 gemm GMMA_64x24x64_F32E5M2E4M3_SS_TN](sm90-gemm-operand-bindings-36.md)　`GMMA_64x24x64_F32E5M2E4M3_SS_TN … GMMA_64x48x64_S32S8U8_SS_TN_SATURATE`

- [SM90 gemm GMMA_64x48x64_S32U8S8_RS_TN](sm90-gemm-operand-bindings-37.md)　`GMMA_64x48x64_S32U8S8_RS_TN … GMMA_64x80x64_F32E4M3E5M2_RS_TN`

- [SM90 gemm GMMA_64x80x64_F32E4M3E5M2_SS_TN](sm90-gemm-operand-bindings-38.md)　`GMMA_64x80x64_F32E4M3E5M2_SS_TN … Copy_Traits〈SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_〉`

- [SM90 gemm Copy_Traits<SM90_TMA_LOAD_MULTICAS](sm90-gemm-operand-bindings-39.md)　`Copy_Traits〈SM90_TMA_LOAD_MULTICAST_OP, NumBitsPerTMA〉 … SM90StructuredSparseCompressor`

- [SM90 gemm SM90StructuredSparseCompressor](sm90-gemm-operand-bindings-40.md)　`SM90StructuredSparseCompressor … SM90_device_conv3d_dgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc`

- [SM90 gemm SM90_device_conv3d_dgrad_implicitg](sm90-gemm-operand-bindings-41.md)　`SM90_device_conv3d_dgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc … SM90_device_conv1d_fprop_implicitgemm_tf32nwc_tf32nwc_f32nwc_ten`

- [SM90 gemm SM90_device_conv1d_fprop_implicitg](sm90-gemm-operand-bindings-42.md)　`SM90_device_conv1d_fprop_implicitgemm_tf32nwc_tf32nwc_f32nwc_ten … SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_`

- [SM90 gemm SM90_device_conv2d_fprop_implicitg](sm90-gemm-operand-bindings-43.md)　`SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_ … SM90_device_conv1d_wgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tenso`

- [SM90 gemm SM90_device_conv1d_wgrad_implicitg](sm90-gemm-operand-bindings-44.md)　`SM90_device_conv1d_wgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tenso … SM90_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc`

- [SM90 gemm SM90_device_conv3d_wgrad_implicitg](sm90-gemm-operand-bindings-45.md)　`SM90_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc … SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 64x128x16_32x64x`

- [SM90 gemm SM90_Device_Gemm_f64t_f64n_f64t_te](sm90-gemm-operand-bindings-46.md)　`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 64x64x16_32x32x1 … SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpsp`

- [SM90 gemm SM90_Device_Gemm_f16n_f16n_f16n_al](sm90-gemm-operand-bindings-47.md)　`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpsp … SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16 / 64x64x64`

- [SM90 gemm SM90_Device_Gemm_f16n_f16n_f16n_te](sm90-gemm-operand-bindings-48.md)　`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32 / 128x128x32 … SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecializ`

- [SM90 gemm SM90_Device_Gemm_f16n_f16n_f32n_te](sm90-gemm-operand-bindings-49.md)　`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecializ … SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative /`

- [SM90 gemm SM90_Device_Gemm_f16t_f16n_f32t_te](sm90-gemm-operand-bindings-50.md)　`SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_e … SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f16_persistent_Ep`

- [SM90 gemm SM90_Device_Gemm_f16t_f16n_f16t_te](sm90-gemm-operand-bindings-51.md)　`SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f16_persistent_Ep … SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_ep`

- [SM90 gemm SM90_Device_Gemm_f16t_f16n_f32t_te](sm90-gemm-operand-bindings-52.md)　`SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_ep … SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pin`

- [SM90 gemm SM90_Device_Gemm_f16t_f16t_f32n_te](sm90-gemm-operand-bindings-53.md)　`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pin … SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative`

- [SM90 gemm SM90_Device_Gemm_e4m3t_e4m3n_f32t_](sm90-gemm-operand-bindings-54.md)　`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32_cooperative … SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x1`

- [SM90 gemm SM90_Device_Gemm_e4m3t_e4m3n_e4m3n](sm90-gemm-operand-bindings-55.md)　`SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x1 … SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128`

- [SM90 gemm SM90_Device_Gemm_s8t_s8n_s8n_tenso](sm90-gemm-operand-bindings-56.md)　`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_1x … SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x`

- [SM90 gemm SM90_Device_Gemm_tf32t_tf32t_f32n_](sm90-gemm-operand-bindings-57.md)　`SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x … SM90_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 32x32x16`

- [SM90 gemm SM90_Device_Trmm_f64t_f64t_f64n_rs](sm90-gemm-operand-bindings-58.md)　`SM90_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x64x16 … SM90StructuredSparseCompressorLegacy`

- [SM90 mma MMA_16x8x16_C64C64C64C64_TN](sm90-mma-operand-bindings-1.md)　`MMA_16x8x16_C64C64C64C64_TN … MMA_64x16x32_S32S8U8_SS_TN`

- [SM90 mma MMA_64x16x32_S32S8U8_SS_TN_SATURAT](sm90-mma-operand-bindings-2.md)　`MMA_64x16x32_S32S8U8_SS_TN_SATURATE … MMA_64x256x32_S32S8S8_RS_TN_SATURATE`

- [SM90 mma MMA_64x256x32_S32S8S8_SS_TN](sm90-mma-operand-bindings-3.md)　`MMA_64x256x32_S32S8S8_SS_TN … MMA_64x64x32_F32E5M2E4M3_RS_TN`

- [SM90 mma MMA_64x64x32_F32E5M2E4M3_SS_TN](sm90-mma-operand-bindings-4.md)　`MMA_64x64x32_F32E5M2E4M3_SS_TN … MMA_64x96x32_F16E5M2E5M2_SS_TN`

- [SM90 mma MMA_64x96x32_F32E4M3E4M3_RS_TN](sm90-mma-operand-bindings-5.md)　`MMA_64x96x32_F32E4M3E4M3_RS_TN … MMA_64x112x32_S32S8S8_SS_TN`

- [SM90 mma MMA_64x112x32_S32S8S8_SS_TN_SATURA](sm90-mma-operand-bindings-6.md)　`MMA_64x112x32_S32S8S8_SS_TN_SATURATE … MMA_64x144x32_F16E5M2E4M3_SS_TN`

- [SM90 mma MMA_64x144x32_F16E5M2E5M2_RS_TN](sm90-mma-operand-bindings-7.md)　`MMA_64x144x32_F16E5M2E5M2_RS_TN … MMA_64x160x32_S32S8S8_RS_TN`

- [SM90 mma MMA_64x160x32_S32S8S8_RS_TN_SATURA](sm90-mma-operand-bindings-8.md)　`MMA_64x160x32_S32S8S8_RS_TN_SATURATE … MMA_64x176x32_S32U8S8_SS_TN_SATURATE`

- [SM90 mma MMA_64x176x32_S32U8U8_RS_TN](sm90-mma-operand-bindings-9.md)　`MMA_64x176x32_S32U8U8_RS_TN … MMA_64x208x32_F32E5M2E5M2_RS_TN`

- [SM90 mma MMA_64x208x32_F32E5M2E5M2_SS_TN](sm90-mma-operand-bindings-10.md)　`MMA_64x208x32_F32E5M2E5M2_SS_TN … MMA_64x224x32_S32U8S8_RS_TN_SATURATE`

- [SM90 mma MMA_64x224x32_S32U8S8_SS_TN](sm90-mma-operand-bindings-11.md)　`MMA_64x224x32_S32U8S8_SS_TN … MMA_64x248x16_F32BF16BF16_RS`

- [SM90 mma MMA_64x248x16_F32BF16BF16_SS](sm90-mma-operand-bindings-12.md)　`MMA_64x248x16_F32BF16BF16_SS … MMA_64x40x32_F16E5M2E5M2_SS_TN`

- [SM90 mma MMA_64x40x32_F32E4M3E4M3_RS_TN](sm90-mma-operand-bindings-13.md)　`MMA_64x40x32_F32E4M3E4M3_RS_TN … MMA_64x72x16_F16F16F16_RS`

- [SM90 mma MMA_64x72x16_F16F16F16_SS](sm90-mma-operand-bindings-14.md)　`MMA_64x72x16_F16F16F16_SS … MMA_64x88x32_F16E5M2E4M3_SS_TN`

- [SM90 mma MMA_64x88x32_F16E5M2E5M2_RS_TN](sm90-mma-operand-bindings-15.md)　`MMA_64x88x32_F16E5M2E5M2_RS_TN … GMMA_64x16x64_F32E5M2E5M2_RS_TN`

- [SM90 mma GMMA_64x16x64_F32E5M2E5M2_SS_TN](sm90-mma-operand-bindings-16.md)　`GMMA_64x16x64_F32E5M2E5M2_SS_TN … GMMA_64x256x64_F32E4M3E4M3_SS_TN`

- [SM90 mma GMMA_64x256x64_F32E4M3E5M2_RS_TN](sm90-mma-operand-bindings-17.md)　`GMMA_64x256x64_F32E4M3E5M2_RS_TN … GMMA_64x64x64_F16E5M2E4M3_RS_TN`

- [SM90 mma GMMA_64x64x64_F16E5M2E4M3_SS_TN](sm90-mma-operand-bindings-18.md)　`GMMA_64x64x64_F16E5M2E4M3_SS_TN … GMMA_64x96x32_F32F16F16_SS`

- [SM90 mma GMMA_64x96x64_F16E4M3E4M3_RS_TN](sm90-mma-operand-bindings-19.md)　`GMMA_64x96x64_F16E4M3E4M3_RS_TN … GMMA_64x112x64_F32E4M3E5M2_RS_TN`

- [SM90 mma GMMA_64x112x64_F32E4M3E5M2_SS_TN](sm90-mma-operand-bindings-20.md)　`GMMA_64x112x64_F32E4M3E5M2_SS_TN … GMMA_64x144x32_F32BF16BF16_SS`

- [SM90 mma GMMA_64x144x32_F32F16F16_RS](sm90-mma-operand-bindings-21.md)　`GMMA_64x144x32_F32F16F16_RS … GMMA_64x160x64_F32E4M3E4M3_RS_TN`

- [SM90 mma GMMA_64x160x64_F32E4M3E4M3_SS_TN](sm90-mma-operand-bindings-22.md)　`GMMA_64x160x64_F32E4M3E4M3_SS_TN … GMMA_64x176x64_S32S8S8_SS_TN_SATURATE`

- [SM90 mma GMMA_64x176x64_S32S8U8_RS_TN](sm90-mma-operand-bindings-23.md)　`GMMA_64x176x64_S32S8U8_RS_TN … GMMA_64x208x64_F16E5M2E5M2_RS_TN`

- [SM90 mma GMMA_64x208x64_F16E5M2E5M2_SS_TN](sm90-mma-operand-bindings-24.md)　`GMMA_64x208x64_F16E5M2E5M2_SS_TN … GMMA_64x224x64_S32S8S8_RS_TN_SATURATE`

- [SM90 mma GMMA_64x224x64_S32S8S8_SS_TN](sm90-mma-operand-bindings-25.md)　`GMMA_64x224x64_S32S8S8_SS_TN … GMMA_64x240x64_S32U8U8_RS_TN`

- [SM90 mma GMMA_64x240x64_S32U8U8_RS_TN_SATUR](sm90-mma-operand-bindings-26.md)　`GMMA_64x240x64_S32U8U8_RS_TN_SATURATE … GMMA_64x40x32_F32F16F16_SS`

- [SM90 mma GMMA_64x40x64_F16E4M3E4M3_RS_TN](sm90-mma-operand-bindings-27.md)　`GMMA_64x40x64_F16E4M3E4M3_RS_TN … GMMA_64x56x64_F32E4M3E5M2_RS_TN`

- [SM90 mma GMMA_64x56x64_F32E4M3E5M2_SS_TN](sm90-mma-operand-bindings-28.md)　`GMMA_64x56x64_F32E4M3E5M2_SS_TN … GMMA_64x88x32_F32BF16BF16_SS`

- [SM90 mma GMMA_64x88x32_F32F16F16_RS](sm90-mma-operand-bindings-29.md)　`GMMA_64x88x32_F32F16F16_RS … Mma`

[返回CuTe C++ 的张量视图、atom 和流水 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)
