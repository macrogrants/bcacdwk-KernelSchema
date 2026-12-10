# CUDA 的数据路径、启动配置与验收 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[BLACKWELL 源码中的配置、输入和验收](#category-2797aa103) · [HOPPER 源码中的配置、输入和验收](#category-c81fd6164) · [PORTABLE 源码中的配置、输入和验收](#category-ad8ee0625) · [SM100 源码中的配置、输入和验收](#category-d9935fe34) · [SM103 源码中的配置、输入和验收](#category-7a94cf2df) · [SM120 源码中的配置、输入和验收](#category-261ba1053) · [SM50 源码中的配置、输入和验收](#category-ba699996b) · [SM60 源码中的配置、输入和验收](#category-e7eab413f) · [SM70 源码中的配置、输入和验收](#category-2d0674909) · [SM75 源码中的配置、输入和验收](#category-14216d3a2) · [SM80 源码中的配置、输入和验收](#category-4df04178c) · [SM89 源码中的配置、输入和验收](#category-e089fb2dc) · [SM90 源码中的配置、输入和验收](#category-907c823e8)

<a id="category-2797aa103"></a>

## BLACKWELL 源码中的配置、输入和验收

- [BLACKWELL configuration 条件（1）](blackwell-configuration-source-conditions-1.md)　`70_blackwell_fp16_gemm … 75_blackwell_grouped_gemm`

- [BLACKWELL configuration 条件（2）](blackwell-configuration-source-conditions-2.md)　`75_blackwell_grouped_gemm … 78_blackwell_emulated_bf16x9_gemm`

- [BLACKWELL configuration 条件（3）](blackwell-configuration-source-conditions-3.md)　`78_blackwell_emulated_bf16x9_gemm … 87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`

- [BLACKWELL configuration 条件（4）](blackwell-configuration-source-conditions-4.md)　`dense_gemm_3 … 81_blackwell_grouped_gemm_groupwise`

- [BLACKWELL configuration 条件（5）](blackwell-configuration-source-conditions-5.md)　`81_blackwell_grouped_gemm_groupwise … ExampleRunner`

- [BLACKWELL configuration 条件（6）](blackwell-configuration-source-conditions-6.md)　`ExampleRunner … FmhaKernelBwdSumOdO`

- [BLACKWELL configuration 条件（7）](blackwell-configuration-source-conditions-7.md)　`FmhaKernelBwdSumOdO … Sm100BlockScaledPersistentDenseGemmKernel.__init__`

- [BLACKWELL configuration 条件（8）](blackwell-configuration-source-conditions-8.md)　`Sm100BlockScaledPersistentDenseGemmKernel.__init__ … kernel`

- [BLACKWELL configuration 条件（9）](blackwell-configuration-source-conditions-9.md)　`kernel … triton_w8a8_block_fp8_matmul`

- [BLACKWELL launch 条件](blackwell-launch-source-conditions.md)　`plan … SSD::run`

<a id="category-c81fd6164"></a>

## HOPPER 源码中的配置、输入和验收

- [HOPPER configuration 条件（1）](hopper-configuration-source-conditions-1.md)　`113_hopper_gemm_fused_act … 69_hopper_mixed_dtype_grouped_gemm`

- [HOPPER configuration 条件（2）](hopper-configuration-source-conditions-2.md)　`69_hopper_mixed_dtype_grouped_gemm … 55_hopper_int4_bf16_gemm`

- [HOPPER configuration 条件（3）](hopper-configuration-source-conditions-3.md)　`55_hopper_int4_bf16_gemm … ::allocate`

- [HOPPER configuration 条件（4）](hopper-configuration-source-conditions-4.md)　`::compute_stage_count_or_override_prefetch … FP8CollectiveMainloop`

- [HOPPER configuration 条件（5）](hopper-configuration-source-conditions-5.md)　`FP8CollectiveMainloop … FmhaKernelTmaWarpSpecialized`

- [HOPPER configuration 条件（6）](hopper-configuration-source-conditions-6.md)　`FmhaKernelTmaWarpSpecialized … test_flash_attn_varlen_output`

- [HOPPER launch 条件](hopper-launch-source-conditions.md)　`gather_kernel … Universal::run`

<a id="category-ad8ee0625"></a>

## PORTABLE 源码中的配置、输入和验收

- [PORTABLE configuration 条件（1）](portable-configuration-source-conditions-1.md)　`ampere_gemm_universal_streamk … hgemm_mma_stage_tn_swizzle`

- [PORTABLE configuration 条件（2）](portable-configuration-source-conditions-2.md)　`hgemm_mma_stage_tn_swizzle … ffpa_attn_fwd_fp16_hdim640`

- [PORTABLE configuration 条件（3）](portable-configuration-source-conditions-3.md)　`ffpa_attn_fwd_fp16_hdim704 … flash_attn_mma_share_qkv_F32F16F16F32_rr`

- [PORTABLE configuration 条件（4）](portable-configuration-source-conditions-4.md)　`flash_attn_mma_share_qkv_Os2g … library`

- [PORTABLE configuration 条件（5）](portable-configuration-source-conditions-5.md)　`library … flash_attn_mma_tiling_qk_swizzle_qkv`

- [PORTABLE configuration 条件（6）](portable-configuration-source-conditions-6.md)　`flash_attn_mma_tiling_qkv_swizzle_q … flash_attn_mma_tiling_qkv`

- [PORTABLE configuration 条件（7）](portable-configuration-source-conditions-7.md)　`flash_attn_mma_tiling_qkv_F32F16F16F32 … flash_attn_mma_share_qkv_swizzle_qkv`

- [PORTABLE configuration 条件（8）](portable-configuration-source-conditions-8.md)　`flash_attn_mma_share_kv_swizzle_qkv … notes-v2`

- [PORTABLE configuration 条件（9）](portable-configuration-source-conditions-9.md)　`notes-v2 … hgemm_mma_stage_swizzle`

- [PORTABLE configuration 条件（10）](portable-configuration-source-conditions-10.md)　`hgemm_mma_stage_swizzle … flash_attn_mma_tiling_qkv_swizzle_qkv`

- [PORTABLE configuration 条件（11）](portable-configuration-source-conditions-11.md)　`flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32 … flash_attn_mma_share_qkv_swizzle_qk`

- [PORTABLE configuration 条件（12）](portable-configuration-source-conditions-12.md)　`flash_attn_mma_share_qkv_swizzle_qkv … hgemm_mma_stage`

- [PORTABLE configuration 条件（13）](portable-configuration-source-conditions-13.md)　`hgemm_mma_stage … test_fp4_quantize`

- [PORTABLE configuration 条件（14）](portable-configuration-source-conditions-14.md)　`test_fp4_quantize_padding … flash_attn_mma_share_kv_swizzle_qkv`

- [PORTABLE configuration 条件（15）](portable-configuration-source-conditions-15.md)　`flash_attn_mma_share_qkv_swizzle_qk … catch2_test_block_load_to_shared`

- [PORTABLE configuration 条件（16）](portable-configuration-source-conditions-16.md)　`catch2_test_block_load_to_shared … fp4Op`

- [PORTABLE configuration 条件（17）](portable-configuration-source-conditions-17.md)　`fp8Quantize … hgemv_cute`

- [PORTABLE configuration 条件（18）](portable-configuration-source-conditions-18.md)　`hgemv_cute … cooperative_gemm`

- [PORTABLE configuration 条件（19）](portable-configuration-source-conditions-19.md)　`cooperative_gemm … atomic.uninitialized.pass`

- [PORTABLE configuration 条件（20）](portable-configuration-source-conditions-20.md)　`base … ::BatchPODWithKVCacheTensorDispatched`

- [PORTABLE configuration 条件（21）](portable-configuration-source-conditions-21.md)　`::BatchPODWithKVCacheTensorDispatched … ::PODWithKVCacheTensorDispatched`

- [PORTABLE configuration 条件（22）](portable-configuration-source-conditions-22.md)　`::PODWithKVCacheTensorDispatched … ::TEST`

- [PORTABLE configuration 条件（23）](portable-configuration-source-conditions-23.md)　`::TEST`

- [PORTABLE configuration 条件（24）](portable-configuration-source-conditions-24.md)　`::TEST … ::TestAllEVT`

- [PORTABLE configuration 条件（25）](portable-configuration-source-conditions-25.md)　`::TestAllEVT … ::attention_with_kvcache_prefill_bf16_multi_stage_kernel`

- [PORTABLE configuration 条件（26）](portable-configuration-source-conditions-26.md)　`::attention_with_kvcache_prefill_bf16_multi_stage_kernel … ::combine`

- [PORTABLE configuration 条件（27）](portable-configuration-source-conditions-27.md)　`::combine_attn_seqk_parallel … ::compute_sfm_v`

- [PORTABLE configuration 条件（28）](portable-configuration-source-conditions-28.md)　`::compute_source_needed_ … ::dispatch`

- [PORTABLE configuration 条件（29）](portable-configuration-source-conditions-29.md)　`::dispatch … ::fused_sampler_temperature_kernel`

- [PORTABLE configuration 条件（30）](portable-configuration-source-conditions-30.md)　`::fused_sampler_temperature_kernel … ::group_gemm_fp8_multistage_async`

- [PORTABLE configuration 条件（31）](portable-configuration-source-conditions-31.md)　`::group_gemm_fp8_multistage_kernel … ::kernel`

- [PORTABLE configuration 条件（32）](portable-configuration-source-conditions-32.md)　`::lanunch_hgemm_wgmma_m64n128k16_tn … ::main`

- [PORTABLE configuration 条件（33）](portable-configuration-source-conditions-33.md)　`::main … ::namespace detail::radix_sort`

- [PORTABLE configuration 条件（34）](portable-configuration-source-conditions-34.md)　`::namespace detail::radix_sort … ::operator()`

- [PORTABLE configuration 条件（35）](portable-configuration-source-conditions-35.md)　`::padDstate … ::role_update_state_horizontal`

- [PORTABLE configuration 条件（36）](portable-configuration-source-conditions-36.md)　`::role_update_state_horizontal … ::sm90_dispatch_moe_mixed_dtype_gemm_to_cutlass`

- [PORTABLE configuration 条件（37）](portable-configuration-source-conditions-37.md)　`::sm90_generic_mixed_moe_gemm_kernelLauncher … ::update_state_simple`

- [PORTABLE configuration 条件（38）](portable-configuration-source-conditions-38.md)　`::update_state_simple … AgentRadixSortHistogramPolicy`

- [PORTABLE configuration 条件（39）](portable-configuration-source-conditions-39.md)　`AgentRadixSortHistogramPolicy … AttentionBackwardKernel`

- [PORTABLE configuration 条件（40）](portable-configuration-source-conditions-40.md)　`AttentionKVCachePrefillConfig … BlockMergeSortStrategy::Sort`

- [PORTABLE configuration 条件（41）](portable-configuration-source-conditions-41.md)　`BlockMergeSortStrategy::Sort … ChunkDeltaRulePreScanFused.__init__`

- [PORTABLE configuration 条件（42）](portable-configuration-source-conditions-42.md)　`ChunkDeltaRulePreScanFused.__init__ … ConvTestbed`

- [PORTABLE configuration 条件（43）](portable-configuration-source-conditions-43.md)　`ConvTestbed … CreateGemmOperator`

- [PORTABLE configuration 条件（44）](portable-configuration-source-conditions-44.md)　`CreateGemmOperator … CreateSparseGemmOperator`

- [PORTABLE configuration 条件（45）](portable-configuration-source-conditions-45.md)　`CreateSparseGemmOperator … DefaultGemmConfigurationToCutlass3Types`

- [PORTABLE configuration 条件（46）](portable-configuration-source-conditions-46.md)　`DefaultGemmConfigurationToCutlass3Types … DefaultKernel`

- [PORTABLE configuration 条件（47）](portable-configuration-source-conditions-47.md)　`DefaultKernel … DefaultMmaCore`

- [PORTABLE configuration 条件（48）](portable-configuration-source-conditions-48.md)　`DefaultMmaCore … DefaultMmaCoreWithAccessSize`

- [PORTABLE configuration 条件（49）](portable-configuration-source-conditions-49.md)　`DefaultMmaCoreWithAccessSize … DispatchScan`

- [PORTABLE configuration 条件（50）](portable-configuration-source-conditions-50.md)　`DispatchScan::Invoke … EmitGemmGroupedInstance.emit`

- [PORTABLE configuration 条件（51）](portable-configuration-source-conditions-51.md)　`EmitGemmGroupedInstance.emit … EpilogueWithAbsMax::compute_source_needed_`

- [PORTABLE configuration 条件（52）](portable-configuration-source-conditions-52.md)　`EpilogueWithAbsMax::compute_source_needed_ … Flash_bwd_kernel_traits`

- [PORTABLE configuration 条件（53）](portable-configuration-source-conditions-53.md)　`Flash_bwd_kernel_traits … GemmArguments2x.__init__`

- [PORTABLE configuration 条件（54）](portable-configuration-source-conditions-54.md)　`GemmArguments2x.__init__ … GemmWithKReduction`

- [PORTABLE configuration 条件（55）](portable-configuration-source-conditions-55.md)　`GemmWithKReduction … GenerateSM100_SparseTensorOp_32b_UMMA_gemm`

- [PORTABLE configuration 条件（56）](portable-configuration-source-conditions-56.md)　`GenerateSM100_SparseTensorOp_32b_UMMA_gemm … GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`

- [PORTABLE configuration 条件（57）](portable-configuration-source-conditions-57.md)　`GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm … GenerateSM100_TensorOp_16b_UMMA_conv3x`

- [PORTABLE configuration 条件（58）](portable-configuration-source-conditions-58.md)　`GenerateSM100_TensorOp_16b_UMMA_conv3x … GenerateSM100_TensorOp_16b_UMMA_gemm_stream_k`

- [PORTABLE configuration 条件（59）](portable-configuration-source-conditions-59.md)　`GenerateSM100_TensorOp_16b_UMMA_gemm_stream_k … GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`

- [PORTABLE configuration 条件（60）](portable-configuration-source-conditions-60.md)　`GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled … GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`

- [PORTABLE configuration 条件（61）](portable-configuration-source-conditions-61.md)　`GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm … GenerateSM100_TensorOp_fp8_UMMA_gemm`

- [PORTABLE configuration 条件（62）](portable-configuration-source-conditions-62.md)　`GenerateSM100_TensorOp_fp8_UMMA_gemm … GenerateSM100_TensorOp_int8_UMMA_gemm`

- [PORTABLE configuration 条件（63）](portable-configuration-source-conditions-63.md)　`GenerateSM100_TensorOp_int8_UMMA_gemm … GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`

- [PORTABLE configuration 条件（64）](portable-configuration-source-conditions-64.md)　`GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled … GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`

- [PORTABLE configuration 条件（65）](portable-configuration-source-conditions-65.md)　`GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled … GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_s`

- [PORTABLE configuration 条件（66）](portable-configuration-source-conditions-66.md)　`GenerateSM120_Sparse_TensorOp_mixed_8bits_UMMA_gemm_with_block_s … GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`

- [PORTABLE configuration 条件（67）](portable-configuration-source-conditions-67.md)　`GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise … GenerateSM60_Simt_DepthwiseConv2d`

- [PORTABLE configuration 条件（68）](portable-configuration-source-conditions-68.md)　`GenerateSM60_Simt_DepthwiseConv2d … GenerateSM75_TensorOp_1688`

- [PORTABLE configuration 条件（69）](portable-configuration-source-conditions-69.md)　`GenerateSM75_TensorOp_1688 … GenerateSM75_TensorOp_8832_Interleaved`

- [PORTABLE configuration 条件（70）](portable-configuration-source-conditions-70.md)　`GenerateSM75_TensorOp_8832_Interleaved … GenerateSM80_Simt_f32`

- [PORTABLE configuration 条件（71）](portable-configuration-source-conditions-71.md)　`GenerateSM80_Simt_f32 … GenerateSM80_TensorOp_16816_mixed_input_upcast_a`

- [PORTABLE configuration 条件（72）](portable-configuration-source-conditions-72.md)　`GenerateSM80_TensorOp_16816_mixed_input_upcast_a … GenerateSM80_TensorOp_16832_TN`

- [PORTABLE configuration 条件（73）](portable-configuration-source-conditions-73.md)　`GenerateSM80_TensorOp_16832_TN … GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`

- [PORTABLE configuration 条件（74）](portable-configuration-source-conditions-74.md)　`GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b … GenerateSM80_TensorOp_1688_complex`

- [PORTABLE configuration 条件（75）](portable-configuration-source-conditions-75.md)　`GenerateSM80_TensorOp_1688_complex … GenerateSM80_TensorOp_1688_trmm`

- [PORTABLE configuration 条件（76）](portable-configuration-source-conditions-76.md)　`GenerateSM80_TensorOp_1688_trmm … GenerateSM80_TensorOp_884_symm`

- [PORTABLE configuration 条件（77）](portable-configuration-source-conditions-77.md)　`GenerateSM80_TensorOp_884_symm … GenerateSM89_TensorOp_16832_fp8`

- [PORTABLE configuration 条件（78）](portable-configuration-source-conditions-78.md)　`GenerateSM89_TensorOp_16832_fp8 … GenerateSM90_Conv3x`

- [PORTABLE configuration 条件（79）](portable-configuration-source-conditions-79.md)　`GenerateSM90_Conv3x … GenerateSM90_TensorOp_1684_symm`

- [PORTABLE configuration 条件（80）](portable-configuration-source-conditions-80.md)　`GenerateSM90_TensorOp_1684_symm … GenerateSM90_TensorOp_int8_WGMMA_gemm`

- [PORTABLE configuration 条件（81）](portable-configuration-source-conditions-81.md)　`GenerateSM90_TensorOp_int8_WGMMA_gemm … HostCollectiveEpilogue`

- [PORTABLE configuration 条件（82）](portable-configuration-source-conditions-82.md)　`HostCollectiveEpilogue … KernelPtrArrayTmaWarpSpecializedCooperativeBlockScaledSm120`

- [PORTABLE configuration 条件（83）](portable-configuration-source-conditions-83.md)　`KernelPtrArrayTmaWarpSpecializedCooperativeBlockScaledSm120 … KernelSparseTmaWarpSpecializedSm100`

- [PORTABLE configuration 条件（84）](portable-configuration-source-conditions-84.md)　`KernelSparseTmaWarpSpecializedSm100 … KernelTmaWarpSpecializedPingpong`

- [PORTABLE configuration 条件（85）](portable-configuration-source-conditions-85.md)　`KernelTmaWarpSpecializedPingpong … KernelTraits`

- [PORTABLE configuration 条件（86）](portable-configuration-source-conditions-86.md)　`KernelTraits … MXFP4QuantizeLinearKernel.kernel`

- [PORTABLE configuration 条件（87）](portable-configuration-source-conditions-87.md)　`MXFP4QuantizeLinearKernel.kernel … MixedInputUtils::dequantize_A_kblock`

- [PORTABLE configuration 条件（88）](portable-configuration-source-conditions-88.md)　`MixedInputUtils::dequantize_A_kblock … NumericArrayConverter〈cutlass::half_t, cutlass::int2b_t, N, Roun`

- [PORTABLE configuration 条件（89）](portable-configuration-source-conditions-89.md)　`NumericArrayConverter〈cutlass::half_t, cutlass::int4b_t, N, Roun … PipelineTest`

- [PORTABLE configuration 条件（90）](portable-configuration-source-conditions-90.md)　`PipelineTest … ReshapeImpl.broadcast`

- [PORTABLE configuration 条件（91）](portable-configuration-source-conditions-91.md)　`ReshapeImpl.broadcast … ScanTileState〈T, false〉`

- [PORTABLE configuration 条件（92）](portable-configuration-source-conditions-92.md)　`ScanTileState〈T, true〉 … TestLogitsPipeCompilation.test_probs_min_p_sample_freq`

- [PORTABLE configuration 条件（93）](portable-configuration-source-conditions-93.md)　`TestMnnvlMemory.test_moe_alltoall_multi_rank_single_gpu … UIDs`

- [PORTABLE configuration 条件（94）](portable-configuration-source-conditions-94.md)　`UIDs … _calculate_block_scale_dims`

- [PORTABLE configuration 条件（95）](portable-configuration-source-conditions-95.md)　`_calculate_block_scale_dims … _dump_function_outputs`

- [PORTABLE configuration 条件（96）](portable-configuration-source-conditions-96.md)　`_dump_function_outputs … _quantize_mxfp8`

- [PORTABLE configuration 条件（97）](portable-configuration-source-conditions-97.md)　`_quantize_mxfp8 … _trtllm_fp4_block_scale_moe_default_routing_reference`

- [PORTABLE configuration 条件（98）](portable-configuration-source-conditions-98.md)　`_trtllm_fp4_block_scale_moe_ds_routing_reference … arch`

- [PORTABLE configuration 条件（99）](portable-configuration-source-conditions-99.md)　`arch`

- [PORTABLE configuration 条件（100）](portable-configuration-source-conditions-100.md)　`arch`

- [PORTABLE configuration 条件（101）](portable-configuration-source-conditions-101.md)　`arch`

- [PORTABLE configuration 条件（102）](portable-configuration-source-conditions-102.md)　`arch … basic_test_multi_dim`

- [PORTABLE configuration 条件（103）](portable-configuration-source-conditions-103.md)　`basic_test_single_dim … build_cudnn_gemm_mxfp8_graph_override_shape`

- [PORTABLE configuration 条件（104）](portable-configuration-source-conditions-104.md)　`build_fi_trace_fn.fi_trace … cutlass`

- [PORTABLE configuration 条件（105）](portable-configuration-source-conditions-105.md)　`cutlass … emit_gemm_kernel_testlist`

- [PORTABLE configuration 条件（106）](portable-configuration-source-conditions-106.md)　`emit_gemm_kernel_testlist`

- [PORTABLE configuration 条件（107）](portable-configuration-source-conditions-107.md)　`emit_gemm_kernel_testlist`

- [PORTABLE configuration 条件（108）](portable-configuration-source-conditions-108.md)　`emit_gemm_kernel_testlist … gated_delta_rule_mtp`

- [PORTABLE configuration 条件（109）](portable-configuration-source-conditions-109.md)　`gated_delta_rule_mtp … gen_device.update_b2b_args`

- [PORTABLE configuration 条件（110）](portable-configuration-source-conditions-110.md)　`gen_device.update_b2b_args … generate_kernel_spec`

- [PORTABLE configuration 条件（111）](portable-configuration-source-conditions-111.md)　`generate_kernel_spec … get_fp4_quantization_module.scaled_fp4_grouped_quant_sm100`

- [PORTABLE configuration 条件（112）](portable-configuration-source-conditions-112.md)　`get_fp4_quantization_module.silu_and_mul_scaled_nvfp4_experts_qu … hyperloglog`

- [PORTABLE configuration 条件（113）](portable-configuration-source-conditions-113.md)　`hyperloglog_ref … merge_init_value_scan_op_t`

- [PORTABLE configuration 条件（114）](portable-configuration-source-conditions-114.md)　`merge_init_value_scan_op_t … nvfp4_quantize_paged_kv_cache`

- [PORTABLE configuration 条件（115）](portable-configuration-source-conditions-115.md)　`nvfp4_quantize_paged_kv_cache … params_t`

- [PORTABLE configuration 条件（116）](portable-configuration-source-conditions-116.md)　`params_t … parse_args`

- [PORTABLE configuration 条件（117）](portable-configuration-source-conditions-117.md)　`parse_block … policy_selector::operator()`

- [PORTABLE configuration 条件（118）](portable-configuration-source-conditions-118.md)　`policy_selector::operator() … routingCustom`

- [PORTABLE configuration 条件（119）](portable-configuration-source-conditions-119.md)　`routingCustom … sm100_tuning`

- [PORTABLE configuration 条件（120）](portable-configuration-source-conditions-120.md)　`sm100_tuning … sm80_tuning`

- [PORTABLE configuration 条件（121）](portable-configuration-source-conditions-121.md)　`sm80_tuning … sm90_tuning`

- [PORTABLE configuration 条件（122）](portable-configuration-source-conditions-122.md)　`sm90_tuning … sparse_mla_reference_torch.scaled_dot_product_attention`

- [PORTABLE configuration 条件（123）](portable-configuration-source-conditions-123.md)　`ssd_combined_fwd … testRmsnormFp4quant`

- [PORTABLE configuration 条件（124）](portable-configuration-source-conditions-124.md)　`testRmsnormFp4quant … test_block_load_store`

- [PORTABLE configuration 条件（125）](portable-configuration-source-conditions-125.md)　`test_block_merge_sort … test_cudnn_prefill`

- [PORTABLE configuration 条件（126）](portable-configuration-source-conditions-126.md)　`test_cudnn_prefill_fp8 … test_fp8_blockscale_gemm`

- [PORTABLE configuration 条件（127）](portable-configuration-source-conditions-127.md)　`test_fp8_blockscale_gemm_dtypes … test_moe_alltoall_prepare.generate_references`

- [PORTABLE configuration 条件（128）](portable-configuration-source-conditions-128.md)　`test_moe_alltoall_single_gpu … test_search_cache_hit_and_miss`

- [PORTABLE configuration 条件（129）](portable-configuration-source-conditions-129.md)　`test_search_cache_preserving_leading_dims_hits_while_flattened_m … test_zero_decay`

- [PORTABLE configuration 条件（130）](portable-configuration-source-conditions-130.md)　`test_zero_state … threadblock`

- [PORTABLE configuration 条件（131）](portable-configuration-source-conditions-131.md)　`threadblock … uninitialized_buffer::__get_allocation_size`

- [PORTABLE configuration 条件（132）](portable-configuration-source-conditions-132.md)　`uninitialized_buffer::__get_data … xqa_batch_decode_with_kv_cache_mla`

- [PORTABLE launch 条件（1）](portable-launch-source-conditions-1.md)　`mat_transpose … data_from_device`

- [PORTABLE launch 条件（2）](portable-launch-source-conditions-2.md)　`data_from_device_2 … sgemm_wmma_tf32_stage`

- [PORTABLE launch 条件（3）](portable-launch-source-conditions-3.md)　`jacobi … warp_spec_with_kvcache_dim128`

- [PORTABLE launch 条件（4）](portable-launch-source-conditions-4.md)　`warp_spec_with_kvcache_fp8_dim128 … device_nhwc_pooling`

- [PORTABLE launch 条件（5）](portable-launch-source-conditions-5.md)　`device_nhwc_pooling … nop`

- [PORTABLE launch 条件（6）](portable-launch-source-conditions-6.md)　`catch2_test_thread_reduce_partial … ::TEST`

- [PORTABLE launch 条件（7）](portable-launch-source-conditions-7.md)　`::TEST … ::TestForEachNDeviceDevice`

- [PORTABLE launch 条件（8）](portable-launch-source-conditions-8.md)　`::TestForEachNDeviceSeq … ::TestTransformIfUnaryNoStencilDevice`

- [PORTABLE launch 条件（9）](portable-launch-source-conditions-9.md)　`::TestTransformReduceDevice … ::group_gemm_fp8_multistage_async`

- [PORTABLE launch 条件（10）](portable-launch-source-conditions-10.md)　`::group_gemm_fp8_scatter_async … ::strided_batch_gemm_dispatch_sm89`

- [PORTABLE launch 条件（11）](portable-launch-source-conditions-11.md)　`::test … Arguments::run`

- [PORTABLE launch 条件（12）](portable-launch-source-conditions-12.md)　`Arguments::run … GemmSoftmax::run`

- [PORTABLE launch 条件（13）](portable-launch-source-conditions-13.md)　`GemmUniversalAdapter〈 GemmKernel_, cute::enable_if_t〈gemm::detai … Testbed::run`

- [PORTABLE launch 条件（14）](portable-launch-source-conditions-14.md)　`Testbed::run … test_spec`

<a id="category-d9935fe34"></a>

## SM100 源码中的配置、输入和验收

- [SM100 configuration 条件（1）](sm100-configuration-source-conditions-1.md)　`sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array … sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`

- [SM100 configuration 条件（2）](sm100-configuration-source-conditions-2.md)　`sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array … sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`

- [SM100 configuration 条件（3）](sm100-configuration-source-conditions-3.md)　`sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array … sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`

- [SM100 configuration 条件（4）](sm100-configuration-source-conditions-4.md)　`sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm … sm100_gemm_f32_f32_f32_simt_align1`

- [SM100 configuration 条件（5）](sm100-configuration-source-conditions-5.md)　`sm100_gemm_f32_f32_f32_simt_align1 … sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`

- [SM100 configuration 条件（6）](sm100-configuration-source-conditions-6.md)　`sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm … sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`

- [SM100 configuration 条件（7）](sm100-configuration-source-conditions-7.md)　`sm100_sp_gemm_f16_f16_f32_f32_f32_streamk … ::KernelTemplate〈D_QK〉::sparse_attn_fwd_kernel_devfunc`

- [SM100 configuration 条件（8）](sm100-configuration-source-conditions-8.md)　`::KernelTemplate〈D_QK〉::sparse_attn_fwd_kernel_devfunc … ::can_implement`

- [SM100 configuration 条件（9）](sm100-configuration-source-conditions-9.md)　`::can_implement`

- [SM100 configuration 条件（10）](sm100-configuration-source-conditions-10.md)　`::can_implement … ::get_workspace_size`

- [SM100 configuration 条件（11）](sm100-configuration-source-conditions-11.md)　`::get_workspace_size … ::initialize_workspace`

- [SM100 configuration 条件（12）](sm100-configuration-source-conditions-12.md)　`::initialize_workspace … ::operator()`

- [SM100 configuration 条件（13）](sm100-configuration-source-conditions-13.md)　`::operator() … ::sm100_cluster_shape_to_im2col_tma_atom_B`

- [SM100 configuration 条件（14）](sm100-configuration-source-conditions-14.md)　`::sm100_cluster_shape_to_tma_atom_A … ::sm100_compute_stage_count_or_override_fast_fp32`

- [SM100 configuration 条件（15）](sm100-configuration-source-conditions-15.md)　`::sm100_compute_stage_count_or_override_fast_fp32 … ::sm100_fp8_fp4_gemm_1d1d_impl`

- [SM100 configuration 条件（16）](sm100-configuration-source-conditions-16.md)　`::sm100_fp8_fp4_gemm_1d1d_impl … ::sm100_make_simt_gmem_tiled_copy_SFA`

- [SM100 configuration 条件（17）](sm100-configuration-source-conditions-17.md)　`::sm100_make_simt_gmem_tiled_copy_SFA … ::sm100_sparse_compute_tile_shape_or_override`

- [SM100 configuration 条件（18）](sm100-configuration-source-conditions-18.md)　`::sm100_sparse_compute_tile_shape_or_override … ::to_underlying_arguments`

- [SM100 configuration 条件（19）](sm100-configuration-source-conditions-19.md)　`::to_underlying_arguments … CollectiveBuilder`

- [SM100 configuration 条件（20）](sm100-configuration-source-conditions-20.md)　`CollectiveBuilder`

- [SM100 configuration 条件（21）](sm100-configuration-source-conditions-21.md)　`CollectiveBuilder`

- [SM100 configuration 条件（22）](sm100-configuration-source-conditions-22.md)　`CollectiveBuilder … CollectiveMma`

- [SM100 configuration 条件（23）](sm100-configuration-source-conditions-23.md)　`CollectiveMma`

- [SM100 configuration 条件（24）](sm100-configuration-source-conditions-24.md)　`CollectiveMma`

- [SM100 configuration 条件（25）](sm100-configuration-source-conditions-25.md)　`CollectiveMma … ConvUniversal`

- [SM100 configuration 条件（26）](sm100-configuration-source-conditions-26.md)　`ConvUniversal … GemmUniversal`

- [SM100 configuration 条件（27）](sm100-configuration-source-conditions-27.md)　`GemmUniversal`

- [SM100 configuration 条件（28）](sm100-configuration-source-conditions-28.md)　`GemmUniversal`

- [SM100 configuration 条件（29）](sm100-configuration-source-conditions-29.md)　`GemmUniversal`

- [SM100 configuration 条件（30）](sm100-configuration-source-conditions-30.md)　`GemmUniversal`

- [SM100 configuration 条件（31）](sm100-configuration-source-conditions-31.md)　`GemmUniversal`

- [SM100 configuration 条件（32）](sm100-configuration-source-conditions-32.md)　`GemmUniversal`

- [SM100 configuration 条件（33）](sm100-configuration-source-conditions-33.md)　`GemmUniversal … KernelTemplate`

- [SM100 configuration 条件（34）](sm100-configuration-source-conditions-34.md)　`KernelTemplate … PersistentTileSchedulerSm100`

- [SM100 configuration 条件（35）](sm100-configuration-source-conditions-35.md)　`PersistentTileSchedulerSm100 … Sm100BlockScaledPersistentDenseGemmKernel._compute_grid`

- [SM100 configuration 条件（36）](sm100-configuration-source-conditions-36.md)　`Sm100BlockScaledPersistentDenseGemmKernel._compute_stages … Sm100FmhaBwdKernelTmaWarpSpecialized`

- [SM100 configuration 条件（37）](sm100-configuration-source-conditions-37.md)　`Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation … Sm100FmhaBwdMlaKernelTmaWarpSpecialized`

- [SM100 configuration 条件（38）](sm100-configuration-source-conditions-38.md)　`Sm100FmhaBwdMlaKernelTmaWarpSpecialized … Sm100FmhaFwdKernelTmaWarpspecialized`

- [SM100 configuration 条件（39）](sm100-configuration-source-conditions-39.md)　`Sm100FmhaFwdKernelTmaWarpspecialized … Sm100FmhaGenKernelWarpspecialized`

- [SM100 configuration 条件（40）](sm100-configuration-source-conditions-40.md)　`Sm100FmhaGenKernelWarpspecializedSchedule … Sm100FmhaMlaKernelTmaWarpspecialized`

- [SM100 configuration 条件（41）](sm100-configuration-source-conditions-41.md)　`Sm100FmhaMlaKernelTmaWarpspecialized … Sm100MlaFwdMainloopTmaWarpspecialized`

- [SM100 configuration 条件（42）](sm100-configuration-source-conditions-42.md)　`Sm100MlaFwdMainloopTmaWarpspecialized::correction_epilogue … cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（43）](sm100-configuration-source-conditions-43.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（44）](sm100-configuration-source-conditions-44.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（45）](sm100-configuration-source-conditions-45.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（46）](sm100-configuration-source-conditions-46.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（47）](sm100-configuration-source-conditions-47.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（48）](sm100-configuration-source-conditions-48.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（49）](sm100-configuration-source-conditions-49.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 configuration 条件（50）](sm100-configuration-source-conditions-50.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（51）](sm100-configuration-source-conditions-51.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（52）](sm100-configuration-source-conditions-52.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（53）](sm100-configuration-source-conditions-53.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（54）](sm100-configuration-source-conditions-54.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（55）](sm100-configuration-source-conditions-55.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（56）](sm100-configuration-source-conditions-56.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（57）](sm100-configuration-source-conditions-57.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（58）](sm100-configuration-source-conditions-58.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m3_f32_`

- [SM100 configuration 条件（59）](sm100-configuration-source-conditions-59.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（60）](sm100-configuration-source-conditions-60.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe4m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（61）](sm100-configuration-source-conditions-61.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe3m2_f32_`

- [SM100 configuration 条件（62）](sm100-configuration-source-conditions-62.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe3m2_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（63）](sm100-configuration-source-conditions-63.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe4m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（64）](sm100-configuration-source-conditions-64.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（65）](sm100-configuration-source-conditions-65.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_`

- [SM100 configuration 条件（66）](sm100-configuration-source-conditions-66.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m3_f32_`

- [SM100 configuration 条件（67）](sm100-configuration-source-conditions-67.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe2m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（68）](sm100-configuration-source-conditions-68.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（69）](sm100-configuration-source-conditions-69.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（70）](sm100-configuration-source-conditions-70.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（71）](sm100-configuration-source-conditions-71.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（72）](sm100-configuration-source-conditions-72.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（73）](sm100-configuration-source-conditions-73.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（74）](sm100-configuration-source-conditions-74.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 configuration 条件（75）](sm100-configuration-source-conditions-75.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_ … cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_f16_e4m3_256x256`

- [SM100 configuration 条件（76）](sm100-configuration-source-conditions-76.md)　`cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_f16_e4m3_256x256 … cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_void_f16_128x128`

- [SM100 configuration 条件（77）](sm100-configuration-source-conditions-77.md)　`cutlass3x_sm100_sptensorop_spgemm_e2m1_e2m1_f32_void_f16_128x128 … cutlass3x_sm100_sptensorop_spgemm_e2m1_e3m2_f32_void_f16_128x128`

- [SM100 configuration 条件（78）](sm100-configuration-source-conditions-78.md)　`cutlass3x_sm100_sptensorop_spgemm_e2m1_e3m2_f32_void_f16_128x128 … cutlass3x_sm100_sptensorop_spgemm_e3m2_e2m1_f32_f16_f16_128x256x`

- [SM100 configuration 条件（79）](sm100-configuration-source-conditions-79.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e2m1_f32_f16_f16_128x256x … cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_128x256x`

- [SM100 configuration 条件（80）](sm100-configuration-source-conditions-80.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_128x256x … cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_256x128`

- [SM100 configuration 条件（81）](sm100-configuration-source-conditions-81.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_256x128 … cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_256x128`

- [SM100 configuration 条件（82）](sm100-configuration-source-conditions-82.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_256x128 … cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x`

- [SM100 configuration 条件（83）](sm100-configuration-source-conditions-83.md)　`cutlass3x_sm100_sptensorop_spgemm_e4m3_e3m2_f32_f16_f16_256x256x … tmem_frg_ws::make`

- [SM100 configuration 条件（84）](sm100-configuration-source-conditions-84.md)　`tmem_frg_ws::make … tmem_sf_frg::make`

- [SM100 launch 条件](sm100-launch-source-conditions.md)　`phase1 … MLA::run`

<a id="category-7a94cf2df"></a>

## SM103 源码中的配置、输入和验收

- [SM103 configuration 条件（1）](sm103-configuration-source-conditions-1.md)　`89_sm103_fp4_ultra_gemm … ::mma_init`

- [SM103 configuration 条件（2）](sm103-configuration-source-conditions-2.md)　`::mma_init … CollectiveMma`

- [SM103 configuration 条件（3）](sm103-configuration-source-conditions-3.md)　`GemmUniversal`

- [SM103 configuration 条件（4）](sm103-configuration-source-conditions-4.md)　`GemmUniversal … Sm103BlockScaledPersistentDenseGemmKernel.kernel`

- [SM103 configuration 条件（5）](sm103-configuration-source-conditions-5.md)　`Sm103BlockScaledPersistentDenseGemmKernel.kernel … torch_ext`

<a id="category-261ba1053"></a>

## SM120 源码中的配置、输入和验收

- [SM120 configuration 条件（1）](sm120-configuration-source-conditions-1.md)　`sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion … sm120_gemm_f4_f6_f32_tensor_op`

- [SM120 configuration 条件（2）](sm120-configuration-source-conditions-2.md)　`sm120_gemm_f4_f6_f32_tensor_op … sm120_gemm_f8_f8_f16_tensor_op`

- [SM120 configuration 条件（3）](sm120-configuration-source-conditions-3.md)　`sm120_gemm_f8_f8_f32_tensor_op … bench_nvfp4_attention_sm120`

- [SM120 configuration 条件（4）](sm120-configuration-source-conditions-4.md)　`_sparse_mla_sm120 … ::can_implement`

- [SM120 configuration 条件（5）](sm120-configuration-source-conditions-5.md)　`::can_implement … ::mma`

- [SM120 configuration 条件（6）](sm120-configuration-source-conditions-6.md)　`::mma … ::sparse_mla_decode_dsv4_kernel`

- [SM120 configuration 条件（7）](sm120-configuration-source-conditions-7.md)　`::sparse_mla_decode_dsv4_kernel … CollectiveMainloopFwd::mma`

- [SM120 configuration 条件（8）](sm120-configuration-source-conditions-8.md)　`CollectiveMma`

- [SM120 configuration 条件（9）](sm120-configuration-source-conditions-9.md)　`CollectiveMma … DeviceGemmMxfp8GemmSm120_`

- [SM120 configuration 条件（10）](sm120-configuration-source-conditions-10.md)　`Flash_fwd_kernel_traits … SM120BlockScaledBuilder`

- [SM120 configuration 条件（11）](sm120-configuration-source-conditions-11.md)　`SM120BlockScaledGemmKernel … TensorMapStorage`

- [SM120 configuration 条件（12）](sm120-configuration-source-conditions-12.md)　`VLoader … kernel_1`

- [SM120 configuration 条件（13）](sm120-configuration-source-conditions-13.md)　`kernel_1`

- [SM120 configuration 条件（14）](sm120-configuration-source-conditions-14.md)　`kernel_1 … kernel_2`

- [SM120 configuration 条件（15）](sm120-configuration-source-conditions-15.md)　`kernel_2 … kernel_3`

- [SM120 configuration 条件（16）](sm120-configuration-source-conditions-16.md)　`kernel_3 … kernel_6`

- [SM120 configuration 条件（17）](sm120-configuration-source-conditions-17.md)　`kernel_6 … torch_ext`

- [SM120 launch 条件](sm120-launch-source-conditions.md)　`sparse_mla_sm120_decode_dsv3_2 … ::scaled_fp4_quant_trans`

<a id="category-ba699996b"></a>

## SM50 源码中的配置、输入和验收

- [SM50 configuration 条件](sm50-configuration-source-conditions.md)　`simt_sm50`

<a id="category-e7eab413f"></a>

## SM60 源码中的配置、输入和验收

- [SM60 configuration 条件](sm60-configuration-source-conditions.md)　`depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_ … depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc`

<a id="category-2d0674909"></a>

## SM70 源码中的配置、输入和验收

- [SM70 configuration 条件（1）](sm70-configuration-source-conditions-1.md)　`gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70 … mma_pipelined_wmma_sm70`

- [SM70 configuration 条件（2）](sm70-configuration-source-conditions-2.md)　`mma_pipelined_wmma_sm70 … GemmUniversal`

- [SM70 launch 条件](sm70-launch-source-conditions.md)　`::gemm_nt … ::gemm_tn`

<a id="category-14216d3a2"></a>

## SM75 源码中的配置、输入和验收

- [SM75 configuration 条件](sm75-configuration-source-conditions.md)　`mma_singlestage_wmma_sm75 … mma_pipelined_wmma_sm75`

<a id="category-4df04178c"></a>

## SM80 源码中的配置、输入和验收

- [SM80 configuration 条件（1）](sm80-configuration-source-conditions-1.md)　`::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80 … DefaultMmaCore`

- [SM80 configuration 条件（2）](sm80-configuration-source-conditions-2.md)　`DefaultMmaCore … DefaultMultistageMmaComplexCore`

- [SM80 configuration 条件（3）](sm80-configuration-source-conditions-3.md)　`DefaultMultistageMmaComplexCore … TestEVTMixed.test_mixed_dag_stream_k`

- [SM80 configuration 条件（4）](sm80-configuration-source-conditions-4.md)　`TestEVTMixed.test_mixed_dag_stream_k … TestbedUtils`

- [SM80 launch 条件](sm80-launch-source-conditions.md)　`fused_moe_gemm_launcher_sm80 … SM80_Device_GemmGrouped_scheduler, 64x64x32_32x32x32`

<a id="category-e089fb2dc"></a>

## SM89 源码中的配置、输入和验收

- [SM89 configuration 条件](sm89-configuration-source-conditions.md)　`AdaBlockwiseGemmTraits`

<a id="category-907c823e8"></a>

## SM90 源码中的配置、输入和验收

- [SM90 configuration 条件（1）](sm90-configuration-source-conditions-1.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm … ::GmmaDescriptor make_gmma_desc`

- [SM90 configuration 条件（2）](sm90-configuration-source-conditions-2.md)　`::GmmaDescriptor make_gmma_desc … ::can_implement`

- [SM90 configuration 条件（3）](sm90-configuration-source-conditions-3.md)　`::can_implement … ::copy_vec_pred`

- [SM90 configuration 条件（4）](sm90-configuration-source-conditions-4.md)　`::copy_vec_pred … ::initialize_workspace`

- [SM90 configuration 条件（5）](sm90-configuration-source-conditions-5.md)　`::initialize_workspace … ::load`

- [SM90 configuration 条件（6）](sm90-configuration-source-conditions-6.md)　`::load … ::mma`

- [SM90 configuration 条件（7）](sm90-configuration-source-conditions-7.md)　`::mma … ::sm90_fp8_mqa_logits`

- [SM90 configuration 条件（8）](sm90-configuration-source-conditions-8.md)　`::sm90_fp8_mqa_logits … ::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dyna`

- [SM90 configuration 条件（9）](sm90-configuration-source-conditions-9.md)　`::smallm_attention_decode_fp8_qpertoken_perhead_kvpertensor_dyna … Arguments`

- [SM90 configuration 条件（10）](sm90-configuration-source-conditions-10.md)　`Arguments … AsyncTranspositionOperandB_1BElementB`

- [SM90 configuration 条件（11）](sm90-configuration-source-conditions-11.md)　`AsyncTranspositionOperandB_1BElementB … CollectiveBuilder`

- [SM90 configuration 条件（12）](sm90-configuration-source-conditions-12.md)　`CollectiveBuilder … CollectiveMma`

- [SM90 configuration 条件（13）](sm90-configuration-source-conditions-13.md)　`CollectiveMma`

- [SM90 configuration 条件（14）](sm90-configuration-source-conditions-14.md)　`CollectiveMma … GemmARUniversal`

- [SM90 configuration 条件（15）](sm90-configuration-source-conditions-15.md)　`GemmARUniversal … GemmUniversal`

- [SM90 configuration 条件（16）](sm90-configuration-source-conditions-16.md)　`GemmUniversal`

- [SM90 configuration 条件（17）](sm90-configuration-source-conditions-17.md)　`GemmUniversal … MetadataOneChunk2to4`

- [SM90 configuration 条件（18）](sm90-configuration-source-conditions-18.md)　`MetadataOneChunk2to4 … PipelineStorage`

- [SM90 configuration 条件（19）](sm90-configuration-source-conditions-19.md)　`PipelineStorage … SM90StructuredSparseCompressor`

- [SM90 configuration 条件（20）](sm90-configuration-source-conditions-20.md)　`SM90StructuredSparseCompressor … Sm90SsdBuilder`

- [SM90 configuration 条件（21）](sm90-configuration-source-conditions-21.md)　`Sm90SsdBuilder … TileSchedulerResponseGetter`

- [SM90 configuration 条件（22）](sm90-configuration-source-conditions-22.md)　`TileSchedulerResponseGetter … _FullyFusedDeltaRuleSm90.kernel`

- [SM90 configuration 条件（23）](sm90-configuration-source-conditions-23.md)　`_FullyFusedDeltaRuleSm90.kernel … sm90`

- [SM90 launch 条件](sm90-launch-source-conditions.md)　`smallm_bf16_dim128_static … Universal::run`

[返回CUDA 的数据路径、启动配置与验收 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
