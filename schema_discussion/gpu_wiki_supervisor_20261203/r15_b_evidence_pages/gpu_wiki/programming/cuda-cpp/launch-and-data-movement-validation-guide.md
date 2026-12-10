# CUDA 的数据路径、启动配置与验收 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[参考缓存的键](#category-da2278049) · [BLACKWELL 实际测试几何](#category-73482e4eb) · [PORTABLE 实际测试几何](#category-2c624260f) · [SM100 实际测试几何](#category-bcdfd31cd) · [SM103 实际测试几何](#category-aaa935d5b) · [SM120 实际测试几何](#category-6e1addd7f) · [SM50 实际测试几何](#category-bcc353000) · [SM60 实际测试几何](#category-49ed1280a) · [SM61 实际测试几何](#category-f70701361) · [SM70 实际测试几何](#category-6239a5767) · [SM72 实际测试几何](#category-5c08c1030) · [SM75 实际测试几何](#category-78eaabd46) · [SM80 实际测试几何](#category-9bfcbc220) · [SM89 实际测试几何](#category-59183e443) · [SM90 实际测试几何](#category-00fc76ec7) · [HOPPER 测试驱动、类型和控制](#category-7ecfcf8d4) · [PORTABLE 测试驱动、类型和控制](#category-cf090e65c) · [SM100 测试驱动、类型和控制](#category-4aca1ecbe) · [SM103 测试驱动、类型和控制](#category-b46645ac5) · [SM120 测试驱动、类型和控制](#category-45f4bbf4a) · [SM50 测试驱动、类型和控制](#category-e4b11a75b) · [SM60 测试驱动、类型和控制](#category-ddb2833e3) · [SM61 测试驱动、类型和控制](#category-61a336954) · [SM80 测试驱动、类型和控制](#category-85b76dd0b) · [SM90 测试驱动、类型和控制](#category-d37ddd4f8) · [BLACKWELL 源码中的配置、输入和验收](#category-2797aa103) · [HOPPER 源码中的配置、输入和验收](#category-c81fd6164) · [PORTABLE 源码中的配置、输入和验收](#category-ad8ee0625) · [SM100 源码中的配置、输入和验收](#category-d9935fe34) · [SM103 源码中的配置、输入和验收](#category-7a94cf2df) · [SM120 源码中的配置、输入和验收](#category-261ba1053) · [SM50 源码中的配置、输入和验收](#category-ba699996b) · [SM60 源码中的配置、输入和验收](#category-e7eab413f) · [SM61 源码中的配置、输入和验收](#category-df7403e40) · [SM70 源码中的配置、输入和验收](#category-2d0674909) · [SM72 源码中的配置、输入和验收](#category-98e409998) · [SM75 源码中的配置、输入和验收](#category-14216d3a2) · [SM80 源码中的配置、输入和验收](#category-4df04178c) · [SM89 源码中的配置、输入和验收](#category-e089fb2dc) · [SM90 源码中的配置、输入和验收](#category-907c823e8) · [HOPPER 算法的实际操作数](#category-294a2096a) · [PORTABLE 算法的实际操作数](#category-48e870b2a)

<a id="category-da2278049"></a>

## 参考缓存的键

- [conv1d 参考缓存](cutlass-conv1d-reference-cases.md)　`dgrad_(1,8,64)_(64,1,16)_padl(0)_padu(0)_str(1)_dil(1)_corr_alph … wgrad_(7,8,256)_(7,8,128)_padl(0)_padu(0)_str(1)_dil(1)_corr_alp`

- [conv2d 参考缓存（1）](cutlass-conv2d-reference-cases-1.md)　`dgrad_(1,8,8,64)_(64,1,1,16)_padl(0,0)_padu(0,0)_str(1,1)_dil(1, … dgrad_1x15x19x160_15x19_224x1x1_pad_h0w0_stride_h1w1_dil_h1w1_co`

- [conv2d 参考缓存（2）](cutlass-conv2d-reference-cases-2.md)　`dgrad_1x15x19x160_15x19_224x1x1_pad_h0w0_stride_h1w1_dil_h1w1_co … dgrad_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_co`

- [conv2d 参考缓存（3）](cutlass-conv2d-reference-cases-3.md)　`dgrad_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_co … dgrad_1x224x224x8_112x112_64x7x7_pad_h3w3_stride_h2w2_dil_h1w1_c`

- [conv2d 参考缓存（4）](cutlass-conv2d-reference-cases-4.md)　`dgrad_1x224x224x8_112x112_64x7x7_pad_h3w3_stride_h2w2_dil_h1w1_c … dgrad_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_co`

- [conv2d 参考缓存（5）](cutlass-conv2d-reference-cases-5.md)　`dgrad_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_co … dgrad_1x7x8x4_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha`

- [conv2d 参考缓存（6）](cutlass-conv2d-reference-cases-6.md)　`dgrad_1x7x8x8_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha … dgrad_3x7x9x4_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha`

- [conv2d 参考缓存（7）](cutlass-conv2d-reference-cases-7.md)　`dgrad_3x7x9x4_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha … fprop_(2,8,8,32)_(256,3,3,32)_padl(1,1)_padu(1,1)_str(1,1)_dil(1`

- [conv2d 参考缓存（8）](cutlass-conv2d-reference-cases-8.md)　`fprop_(2,8,8,32)_(256,3,3,32)_padl(1,1)_padu(1,1)_str(1,1)_dil(1 … fprop_1x13x11x8_8x7_8x1x1_pad_h1w1_stride_h2w2_dil_h1w1_corr_alp`

- [conv2d 参考缓存（9）](cutlass-conv2d-reference-cases-9.md)　`fprop_1x13x11x8_8x7_8x1x1_pad_h1w1_stride_h2w2_dil_h1w1_corr_alp … fprop_1x15x19x40_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr`

- [conv2d 参考缓存（10）](cutlass-conv2d-reference-cases-10.md)　`fprop_1x15x19x48_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv … fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_co`

- [conv2d 参考缓存（11）](cutlass-conv2d-reference-cases-11.md)　`fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_co … fprop_1x224x224x8_112x112_64x7x7_pad_h3w3_stride_h2w2_dil_h1w1_c`

- [conv2d 参考缓存（12）](cutlass-conv2d-reference-cases-12.md)　`fprop_1x224x224x8_112x112_64x7x7_pad_h3w3_stride_h2w2_dil_h1w1_c … fprop_1x23x5x8_12x3_16x3x3_pad_h1w1_stride_h2w2_dil_h1w1_corr_al`

- [conv2d 参考缓存（13）](cutlass-conv2d-reference-cases-13.md)　`fprop_1x23x5x8_12x3_16x3x3_pad_h1w1_stride_h2w2_dil_h1w1_corr_al … fprop_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_co`

- [conv2d 参考缓存（14）](cutlass-conv2d-reference-cases-14.md)　`fprop_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_co … fprop_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_co`

- [conv2d 参考缓存（15）](cutlass-conv2d-reference-cases-15.md)　`fprop_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_co … fprop_1x7x9x32_6x8_8x4x4_pad_h1w1_stride_h1w1_dil_h1w1_conv_alph`

- [conv2d 参考缓存（16）](cutlass-conv2d-reference-cases-16.md)　`fprop_1x7x9x32_6x8_8x4x4_pad_h1w1_stride_h1w1_dil_h1w1_corr_alph … fprop_3x7x9x2_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha`

- [conv2d 参考缓存（17）](cutlass-conv2d-reference-cases-17.md)　`fprop_3x7x9x2_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha … fprop_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_a`

- [conv2d 参考缓存（18）](cutlass-conv2d-reference-cases-18.md)　`fprop_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_a … wgrad_1x13x16x288_7x8_160x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv`

- [conv2d 参考缓存（19）](cutlass-conv2d-reference-cases-19.md)　`wgrad_1x13x16x288_7x8_160x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv … wgrad_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_co`

- [conv2d 参考缓存（20）](cutlass-conv2d-reference-cases-20.md)　`wgrad_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_co … wgrad_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_a`

- [conv2d 参考缓存（21）](cutlass-conv2d-reference-cases-21.md)　`wgrad_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_a … wgrad_1x224x224x8_112x112_64x7x7_pad_h3w3_stride_h2w2_dil_h1w1_c`

- [conv2d 参考缓存（22）](cutlass-conv2d-reference-cases-22.md)　`wgrad_1x224x224x8_112x112_64x7x7_pad_h3w3_stride_h2w2_dil_h1w1_c … wgrad_1x23x5x8_12x3_16x3x3_pad_h1w1_stride_h2w2_dil_h1w1_corr_al`

- [conv2d 参考缓存（23）](cutlass-conv2d-reference-cases-23.md)　`wgrad_1x23x5x8_12x3_16x3x3_pad_h1w1_stride_h2w2_dil_h1w1_corr_al … wgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_co`

- [conv2d 参考缓存（24）](cutlass-conv2d-reference-cases-24.md)　`wgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_co … wgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv`

- [conv2d 参考缓存（25）](cutlass-conv2d-reference-cases-25.md)　`wgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr … wgrad_3x28x28x256_14x14_256x2x2_pad_h0w0_stride_h2w2_dil_h1w1_co`

- [conv2d 参考缓存（26）](cutlass-conv2d-reference-cases-26.md)　`wgrad_3x28x28x256_14x14_256x2x2_pad_h0w0_stride_h2w2_dil_h1w1_co … wgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_a`

- [conv2d 参考缓存（27）](cutlass-conv2d-reference-cases-27.md)　`wgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_a … wgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_a`

- [conv2d_with_broadcast 参考缓存（1）](cutlass-conv2d-with-broadcast-reference-cases-1.md)　`fprop_1x11x7x8_6x4_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alph … fprop_1x7x9x8_6x8_8x4x4_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha`

- [conv2d_with_broadcast 参考缓存（2）](cutlass-conv2d-with-broadcast-reference-cases-2.md)　`fprop_1x7x9x8_6x8_8x4x4_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha … fprop_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_a`

- [conv2d_with_reduction 参考缓存（1）](cutlass-conv2d-with-reduction-reference-cases-1.md)　`fprop_1x11x7x8_6x4_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alph … fprop_1x7x9x8_6x8_8x4x4_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha`

- [conv2d_with_reduction 参考缓存（2）](cutlass-conv2d-with-reduction-reference-cases-2.md)　`fprop_1x7x9x8_6x8_8x4x4_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha … fprop_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_a`

- [conv3d 参考缓存（1）](cutlass-conv3d-reference-cases-1.md)　`dgrad_(1,1,8,8,64)_(64,1,1,1,16)_padl(0,0,0)_padu(0,0,0)_str(1,1 … fprop_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1`

- [conv3d 参考缓存（2）](cutlass-conv3d-reference-cases-2.md)　`fprop_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1 … wgrad_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1`

- [conv3d 参考缓存（3）](cutlass-conv3d-reference-cases-3.md)　`wgrad_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1 … wgrad_1x8x8x8x8_88x8_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_c`

<a id="category-73482e4eb"></a>

## BLACKWELL 实际测试几何

- [BLACKWELL gemm 测试参数](blackwell-gemm-test-inputs.md)　`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x1_St … SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x4_St`

- [BLACKWELL pipeline 测试参数](blackwell-pipeline-test-inputs.md)　`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x1_St … SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x4_St`

<a id="category-2c624260f"></a>

## PORTABLE 实际测试几何

- [PORTABLE epilogue 测试参数（1）](portable-epilogue-test-inputs-1.md)　`Epilogue_thread_gelu_taylor, device_f16 … SM70_Epilogue_threadblock_epilogue, f16_volta_tensor_op_128x256_`

- [PORTABLE epilogue 测试参数（2）](portable-epilogue-test-inputs-2.md)　`SM70_Epilogue_threadblock_epilogue, f16_volta_tensor_op_128x64_6 … SM75_Epilogue_threadblock_epilogue, s4_tensor_op_64x64_32x32x32`

- [PORTABLE epilogue 测试参数（3）](portable-epilogue-test-inputs-3.md)　`SM75_Epilogue_threadblock_epilogue, s4_tensor_op_64x64_64x64x32 … ThreadMap, f32_tensor_op_128x64_64x32x8`

- [PORTABLE epilogue 测试参数（4）](portable-epilogue-test-inputs-4.md)　`ThreadMap, f32_tensor_op_256x128_64x64x8 … ThreadMap, simt_64x128_32x64x1`

- [PORTABLE gemm 测试参数（1）](portable-gemm-test-inputs-1.md)　`GenericLayout, ColumnMajor … SM80_gemm_threadblock_congruous, tensor_op_128x16x64_32x16x64_16`

- [PORTABLE gemm 测试参数（2）](portable-gemm-test-inputs-2.md)　`SM80_gemm_threadblock_congruous, tensor_op_128x32x32_32x32x32_16 … SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x4_Stage7`

- [PORTABLE gemm 测试参数（3）](portable-gemm-test-inputs-3.md)　`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripm`

- [PORTABLE pipeline 测试参数](portable-pipeline-test-inputs.md)　`SM90_Verify_PipelineAsync, Cluster1x1_Stage10 … SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x4_Stage7`

- [PORTABLE primitives 测试参数](portable-primitives-test-inputs.md)　`GenericLayout, ColumnMajor … Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripm`

- [PORTABLE reduce 测试参数](portable-reduce-test-inputs.md)　`Reduction_ReduceSplitK, f32_f32_f16_2_4x64 … Reduction_TensorReduce, nhwc_reduce_w_s32x4`

<a id="category-bcdfd31cd"></a>

## SM100 实际测试几何

- [SM100 epilogue 测试参数](sm100-epilogue-test-inputs.md)　`SM100Only_Device_Gemm_ue4m3xe2m1t_ue4m3xe2m1n_ue4m3xe2m1t_output … SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_output`

- [SM100 gemm 测试参数（1）](sm100-gemm-test-inputs-1.md)　`SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bs … SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32, 256x6`

- [SM100 gemm 测试参数（2）](sm100-gemm-test-inputs-2.md)　`SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32, 64x64 … SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32, 256x2`

- [SM100 gemm 测试参数（3）](sm100-gemm-test-inputs-3.md)　`SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32, 64x19 … SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32, 128x8x6`

- [SM100 gemm 测试参数（4）](sm100-gemm-test-inputs-4.md)　`SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32, 256x16x … SM100Only_Device_Gemm_s8t_s8n_void_s32t_tensor_op_f32, 64x128x12`

- [SM100 gemm 测试参数（5）](sm100-gemm-test-inputs-5.md)　`SM100Only_Device_Gemm_s8t_s8t_void_s32n_tensor_op_f32, 128x128x1 … SM100Only_Device_Gemm_ue8m0xe3m2n_ue8m0xe2m3t_void_bf16t_bstenso`

- [SM100 gemm 测试参数（6）](sm100-gemm-test-inputs-6.md)　`SM100Only_Device_Gemm_ue8m0xe3m2n_ue8m0xe4m3t_void_f32t_bstensor … SM100_Device_Gemm_Planar_cf16n_cf16c_f32n_tensorop_1sm, 128x128x`

- [SM100 gemm 测试参数（7）](sm100-gemm-test-inputs-7.md)　`SM100_Device_Gemm_Planar_cf16n_cf16n_f32n_tensorop_1sm, 64x64x64 … SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_colbias_rel`

- [SM100 gemm 测试参数（8）](sm100-gemm-test-inputs-8.md)　`SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_colbias_rel … SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_ptr_array, 64`

- [SM100 gemm 测试参数（9）](sm100-gemm-test-inputs-9.md)　`SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_ptr_array, 64 … SM100_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f16nwc_tens`

- [SM100 gemm 测试参数（10）](sm100-gemm-test-inputs-10.md)　`SM100_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f16nwc_tens … SM100_device_conv1d_wgrad_implicitgemm_f16nwc_f16nwc_f16nwc_tens`

- [SM100 gemm 测试参数（11）](sm100-gemm-test-inputs-11.md)　`SM100_device_conv1d_wgrad_implicitgemm_f16nwc_f16nwc_f16nwc_tens … SM100_device_conv2d_dgrad_implicitgemm_f8nhwc_f8nhwc_f32nhwc_ten`

- [SM100 gemm 测试参数（12）](sm100-gemm-test-inputs-12.md)　`SM100_device_conv2d_dgrad_implicitgemm_f8nhwc_f8nhwc_f32nhwc_ten … SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_t`

- [SM100 gemm 测试参数（13）](sm100-gemm-test-inputs-13.md)　`SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_t … SM100_device_conv3d_dgrad_implicitgemm_f8ndhwc_f8ndhwc_f16ndhwc_`

- [SM100 gemm 测试参数（14）](sm100-gemm-test-inputs-14.md)　`SM100_device_conv3d_dgrad_implicitgemm_f8ndhwc_f8ndhwc_f16ndhwc_ … SM100_device_conv3d_fprop_implicitgemm_s8ndhwc_s8ndhwc_s32ndhwc_`

- [SM100 gemm 测试参数（15）](sm100-gemm-test-inputs-15.md)　`SM100_device_conv3d_fprop_implicitgemm_s8ndhwc_s8ndhwc_s32ndhwc_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 gemm 测试参数（16）](sm100-gemm-test-inputs-16.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_`

- [SM100 gemm 测试参数（17）](sm100-gemm-test-inputs-17.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 gemm 测试参数（18）](sm100-gemm-test-inputs-18.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_`

- [SM100 gemm 测试参数（19）](sm100-gemm-test-inputs-19.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m3_f32_`

- [SM100 gemm 测试参数（20）](sm100-gemm-test-inputs-20.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe4m3_f32_`

- [SM100 gemm 测试参数（21）](sm100-gemm-test-inputs-21.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m3_ue8m0xe4m3_f32_ … cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 gemm 测试参数（22）](sm100-gemm-test-inputs-22.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 gemm 测试参数（23）](sm100-gemm-test-inputs-23.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_`

- [SM100 gemm 测试参数（24）](sm100-gemm-test-inputs-24.md)　`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe4m3_ue8m0xe4m3_f32_ … cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_128x128`

- [SM100 gemm 测试参数（25）](sm100-gemm-test-inputs-25.md)　`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_128x256 … cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f16_e4m3_128x256`

- [SM100 gemm 测试参数（26）](sm100-gemm-test-inputs-26.md)　`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_f16_e4m3_128x64x … cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x256`

- [SM100 gemm 测试参数（27）](sm100-gemm-test-inputs-27.md)　`cutlass3x_sm100_sptensorop_spgemm_e4m3_e4m3_f32_void_f16_256x64x … cutlass3x_sm100_sptensorop_spgemm_f32_f32_f32_void_f32_128x64x32`

- [SM100 gemm 测试参数（28）](sm100-gemm-test-inputs-28.md)　`cutlass3x_sm100_sptensorop_spgemm_f32_f32_f32_void_f32_256x128x3 … cutlass3x_sm100_sptensorop_spgemm_s8_s8_s32_void_s8_256x64x256_2`

<a id="category-aaa935d5b"></a>

## SM103 实际测试几何

- [SM103 gemm 测试参数](sm103-gemm-test-inputs.md)　`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group,  … SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_arr`

<a id="category-6e1addd7f"></a>

## SM120 实际测试几何

- [SM120 epilogue 测试参数](sm120-epilogue-test-inputs.md)　`SM120_Device_Blockscaled_Gemm_nvf4t_nvf4n_bf16n_tensor_op_f32_f3 … SM120_Device_Blockscaled_Gemm_nvf4t_nvf4n_nvf4t_tensor_op_void_f`

- [SM120 gemm 测试参数](sm120-gemm-test-inputs.md)　`SM120_Device_Blockscaled_Gemm_mxf4t_mxf4n_f32n_tensor_op_f32, 12 … SM120_Device_Sparse_Gemm_e2m1t_e2m1n_f32n_vs64_tensor_op_f32_str`

<a id="category-bcc353000"></a>

## SM50 实际测试几何

- [SM50 gemm 测试参数](sm50-gemm-test-inputs.md)　`SM50_Device_GemmSplitKParallel_f32n_f32n_f32n_simt_f32, 128x128x … SM50_Device_Gemm_fe4m3t_fe4m3n_fe4m3t_simt_f32, 32x64x8_32x64x1`

<a id="category-49ed1280a"></a>

## SM60 实际测试几何

- [SM60 epilogue 测试参数](sm60-epilogue-test-inputs.md)　`SM60_Epilogue_threadblock_epilogue, simt_f16_128x128_64x64x8 … SM60_Epilogue_threadblock_epilogue, simt_f16_64x64_64x64x8`

<a id="category-f70701361"></a>

## SM61 实际测试几何

- [SM61 epilogue 测试参数](sm61-epilogue-test-inputs.md)　`SM61_Epilogue_threadblock_epilogue, simt_f32_i32_128x128_32x64x8 … SM61_Epilogue_threadblock_epilogue, simt_i8_i32_64x128_32x64x8`

- [SM61 gemm 测试参数](sm61-gemm-test-inputs.md)　`SM61_Device_Gemm_s8n_s8n_s32n_simt_s32, 128x128x64_64x64x64 … SM61_Device_Gemm_s8t_s8t_simt_op_dp4a_sliced_k, 32x64x128_32x32x`

<a id="category-6239a5767"></a>

## SM70 实际测试几何

- [SM70 epilogue 测试参数](sm70-epilogue-test-inputs.md)　`SM70_Epilogue_threadblock_epilogue, f16_wmma_tensor_op_64x128_64 … SM70_Epilogue_threadblock_epilogue, f32_wmma_tensor_op_64x64_64x`

- [SM70 gemm 测试参数（1）](sm70-gemm-test-inputs-1.md)　`SM70_Device_GemmPlanarComplex_f16n_f16n_f16n_tensor_op_f32_884,  … SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32, 128x128x32_6`

- [SM70 gemm 测试参数（2）](sm70-gemm-test-inputs-2.md)　`SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32, 256x128x32_6 … SM70_Device_Gemm_f16n_f16t_f32t_volta_tensor_op_f32, 64x128x32_3`

- [SM70 gemm 测试参数（3）](sm70-gemm-test-inputs-3.md)　`SM70_Device_Gemm_f16n_f16t_f32t_volta_tensor_op_f32, 64x64x32_32 … SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16, 64x64x32_32x`

- [SM70 gemm 测试参数（4）](sm70-gemm-test-inputs-4.md)　`SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16, 64x64x32_64x … SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x128x32_32`

- [SM70 gemm 测试参数（5）](sm70-gemm-test-inputs-5.md)　`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x128x32_64 … SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16`

- [SM70 gemm 测试参数（6）](sm70-gemm-test-inputs-6.md)　`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16 … SM70_warp_wmma_row_col_row_f32, 16x16x16_16x16x16_16x16x16`

- [SM70 gemm 测试参数（7）](sm70-gemm-test-inputs-7.md)　`SM70_warp_wmma_row_col_row_f32, 32x8x16_32x8x16_32x8x16 … SM70_warp_wmma_row_row_row_f16, 16x16x16_16x16x16_16x16x16`

<a id="category-5c08c1030"></a>

## SM72 实际测试几何

- [SM72 gemm 测试参数](sm72-gemm-test-inputs.md)　`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 128x128x32_64x … SM75_warp_wmma_row_col_u8, 8x32x16_8x32x16_8x32x16`

<a id="category-78eaabd46"></a>

## SM75 实际测试几何

- [SM75 gemm 测试参数（1）](sm75-gemm-test-inputs-1.md)　`SM70_Device_GemmWithBroadcast_GELU_f16n_f16n_f16n_tensor_op_f32, … SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 256x64x512_64x64x51`

- [SM75 gemm 测试参数（2）](sm75-gemm-test-inputs-2.md)　`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 256x64x512_64x64x51 … SM75_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 32x128x32_32x32x3`

- [SM75 gemm 测试参数（3）](sm75-gemm-test-inputs-3.md)　`SM75_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 32x128x32_32x32x3 … SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x64x128_64x32x12`

- [SM75 gemm 测试参数（4）](sm75-gemm-test-inputs-4.md)　`SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x64x128_64x32x12 … SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 256x128x64_64x64x64`

- [SM75 gemm 测试参数（5）](sm75-gemm-test-inputs-5.md)　`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 256x128x64_64x64x64 … SM75_gemm_threadblock_crosswise, tensor_op_64x128x64_32x64x64_8x`

- [SM75 gemm 测试参数（6）](sm75-gemm-test-inputs-6.md)　`SM75_gemm_threadblock_crosswise, tensor_op_64x128x64_32x64x64_8x … SM75_warp_gemm_tensor_op_crosswise_b1, 128x128x512_64x32x512_8x8`

- [SM75 gemm 测试参数（7）](sm75-gemm-test-inputs-7.md)　`SM75_warp_gemm_tensor_op_crosswise_b1, 128x128x512_64x32x512_8x8 … SM80_Device_GemmWithBroadcast_RELU_f32n_f32n_f32n_tensor_op_f32,`

<a id="category-9bfcbc220"></a>

## SM80 实际测试几何

- [SM80 gemm 测试参数（1）](sm80-gemm-test-inputs-1.md)　`SM80_Device_GemmGroupedScheduler_p128_t128, 64x64x32 … SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64, 64x64`

- [SM80 gemm 测试参数（2）](sm80-gemm-test-inputs-2.md)　`SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64_gaussi … SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x256x1024_64x64x`

- [SM80 gemm 测试参数（3）](sm80-gemm-test-inputs-3.md)　`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x256x512_64x64x5 … SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32, 32x64x8_32x64x1`

- [SM80 gemm 测试参数（4）](sm80-gemm-test-inputs-4.md)　`SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32, 64x128x8_32x64x1 … SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x128x32_64x64x`

- [SM80 gemm 测试参数（5）](sm80-gemm-test-inputs-5.md)　`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x128x64_64x64x … SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 256x32x32_64x32x3`

- [SM80 gemm 测试参数（6）](sm80-gemm-test-inputs-6.md)　`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 256x32x64_64x32x6 … SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32, 64x32x32_32x16x32`

- [SM80 gemm 测试参数（7）](sm80-gemm-test-inputs-7.md)　`SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32, 64x32x64_16x32x64 … SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32`

- [SM80 gemm 测试参数（8）](sm80-gemm-test-inputs-8.md)　`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x64x64_32x32x64 … SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x256x256_64x64x2`

- [SM80 gemm 测试参数（9）](sm80-gemm-test-inputs-9.md)　`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x64x128_64x32x12 … SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 64x128x64_32x64x64`

- [SM80 gemm 测试参数（10）](sm80-gemm-test-inputs-10.md)　`SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 64x256x128_64x64x12 … SM80_Device_Gemm_tf32n_tf32t_f32n_tensor_op_f32, 128x128x32_64x6`

- [SM80 gemm 测试参数（11）](sm80-gemm-test-inputs-11.md)　`SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32, 128x128x16_64x6 … SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_fast_f32, 32x32x16_1`

- [SM80 gemm 测试参数（12）](sm80-gemm-test-inputs-12.md)　`SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_f32, 32x32x16_16x16x … SM80_Device_Herk_cf32n_cf32n_u_tensor_op_fast_f32, 64x64x16_32x3`

- [SM80 gemm 测试参数（13）](sm80-gemm-test-inputs-13.md)　`SM80_Device_Herk_cf64h_cf64n_l_tensor_op_f64, 64x64x16_32x32x16 … SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x16x128`

- [SM80 gemm 测试参数（14）](sm80-gemm-test-inputs-14.md)　`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x16x64_ … SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x256x64`

- [SM80 gemm 测试参数（15）](sm80-gemm-test-inputs-15.md)　`SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x64x64_ … SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32, 64x64x64_3`

- [SM80 gemm 测试参数（16）](sm80-gemm-test-inputs-16.md)　`SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32, 128x128x32 … SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 32x256x128_3`

- [SM80 gemm 测试参数（17）](sm80-gemm-test-inputs-17.md)　`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x128x128_3 … SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align1`

- [SM80 gemm 测试参数（18）](sm80-gemm-test-inputs-18.md)　`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align4 … SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 64x64x16_32x32x16`

- [SM80 gemm 测试参数（19）](sm80-gemm-test-inputs-19.md)　`SM80_Device_Symm_f64n_f64t_rs_u_tensor_op_f64, 32x32x16_16x16x16 … SM80_Device_Syr2kGrouped_f64n_f64t_l_tensor_op_f64, 128x128x16_3`

- [SM80 gemm 测试参数（20）](sm80-gemm-test-inputs-20.md)　`SM80_Device_Syr2kGrouped_f64n_f64t_l_tensor_op_f64, 128x64x16_64 … SM80_Device_Syr2k_f64t_f64n_u_tensor_op_f64, 32x32x16_16x16x16`

- [SM80 gemm 测试参数（21）](sm80-gemm-test-inputs-21.md)　`SM80_Device_Syr2k_tf32n_f32n_l_tensor_op_f32, 128x256x32_64x64x3 … SM80_Device_Syrk_f64n_f64t_u_tensor_op_f64, 32x32x16_16x16x16`

- [SM80 gemm 测试参数（22）](sm80-gemm-test-inputs-22.md)　`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 128x128x16_32x64x16 … SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_un_tensor_op_f64, 64x64x`

- [SM80 gemm 测试参数（23）](sm80-gemm-test-inputs-23.md)　`SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_l_nu_tensor_op_f64, 32x32x … SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64, 32x32x16_`

- [SM80 gemm 测试参数（24）](sm80-gemm-test-inputs-24.md)　`SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64, 64x128x16 … SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_a`

- [SM80 gemm 测试参数（25）](sm80-gemm-test-inputs-25.md)　`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_a … SM80_warp_gemm_complex_tensor_op_f32, 32x32x8_16x8x8_nh`

- [SM80 gemm 测试参数（26）](sm80-gemm-test-inputs-26.md)　`SM80_warp_gemm_complex_tensor_op_f32, 32x32x8_16x8x8_nt … SM80_warp_gemm_sparse_tensor_op_congruous_tf32, 128x128x32_64x64`

- [SM80 gemm 测试参数（27）](sm80-gemm-test-inputs-27.md)　`SM80_warp_gemm_sparse_tensor_op_congruous_tf32, 128x64x64_64x32x … SM80_warp_gemm_tensor_op_congruous_f64, 16x16x4_16x16x4_8x8x4`

- [SM80 gemm 测试参数（28）](sm80-gemm-test-inputs-28.md)　`SM80_warp_gemm_tensor_op_congruous_f64, 32x16x4_32x16x4_8x8x4 … SM80_warp_gemm_tensor_op_crosswise_tf32, 128x128x32_64x32x32_16x`

- [SM80 gemm 测试参数（29）](sm80-gemm-test-inputs-29.md)　`SM80_warp_gemm_tensor_op_crosswise_tf32, 128x128x32_64x64x32_16x … SM80_warp_gemm_tensor_op_tn, tf32_round_128x128x32_64x64x32_16x8`

<a id="category-59183e443"></a>

## SM89 实际测试几何

- [SM89 gemm 测试参数](sm89-gemm-test-inputs.md)　`SM89_Device_Gemm_fe4m3t_fe4m3n_f16t_tensor_op_f16, 128x256x64_64 … SM89_Device_Sparse_Gemm_fe5m2t_fe5m2n_fe5m2t_tensor_op_f32, iden`

<a id="category-00fc76ec7"></a>

## SM90 实际测试几何

- [SM90 gemm 测试参数（1）](sm90-gemm-test-inputs-1.md)　`SM90_Device_Gemm_bf16n_bf16n_bf16n_tensor_op_gmma_f32, 64x128x64 … SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x12`

- [SM90 gemm 测试参数（2）](sm90-gemm-test-inputs-2.md)　`SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x12 … SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative`

- [SM90 gemm 测试参数（3）](sm90-gemm-test-inputs-3.md)　`SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative … SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecializ`

- [SM90 gemm 测试参数（4）](sm90-gemm-test-inputs-4.md)　`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecializ … SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16, 64x128x64`

- [SM90 gemm 测试参数（5）](sm90-gemm-test-inputs-5.md)　`SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16, 64x64x64 … SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_e`

- [SM90 gemm 测试参数（6）](sm90-gemm-test-inputs-6.md)　`SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_e … SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32_warpsp`

- [SM90 gemm 测试参数（7）](sm90-gemm-test-inputs-7.md)　`SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32_warpsp … SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array, 12`

- [SM90 gemm 测试参数（8）](sm90-gemm-test-inputs-8.md)　`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pin … SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast`

- [SM90 gemm 测试参数（9）](sm90-gemm-test-inputs-9.md)　`SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_cooperative_epil … SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x128_1`

- [SM90 gemm 测试参数（10）](sm90-gemm-test-inputs-10.md)　`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x128_1 … SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tenso`

- [SM90 gemm 测试参数（11）](sm90-gemm-test-inputs-11.md)　`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tenso … SM90_device_conv2d_dgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_te`

- [SM90 gemm 测试参数（12）](sm90-gemm-test-inputs-12.md)　`SM90_device_conv2d_dgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_te … SM90_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_te`

- [SM90 gemm 测试参数（13）](sm90-gemm-test-inputs-13.md)　`SM90_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_te … SM90_device_conv3d_fprop_implicitgemm_tf32ndhwc_tf32ndhwc_f32ndh`

- [SM90 gemm 测试参数（14）](sm90-gemm-test-inputs-14.md)　`SM90_device_conv3d_fprop_implicitgemm_tf32ndhwc_tf32ndhwc_f32ndh … SM90_warp_gemm_tensor_op_crosswise_f64, 64x32x16_64x32x16_16x8x4`

<a id="category-7ecfcf8d4"></a>

## HOPPER 测试驱动、类型和控制

- [HOPPER gemm 测试驱动](hopper-gemm-test-drivers.md)　`SM90_CuTe_Hopper, CooperativeGemmSTSM … SM90_CuTe_Hopper, Tma_Store_Tensor_Multimode`

- [HOPPER primitives 测试驱动](hopper-primitives-test-drivers.md)　`SM90_CuTe_Hopper, Stsm … SM90_CuTe_Hopper, Tma_Store_Tensor_Multimode`

<a id="category-cf090e65c"></a>

## PORTABLE 测试驱动、类型和控制

- [PORTABLE attention 测试驱动](portable-attention-test-drivers.md)　`uint128_t, device_arithmetic … uint128_t, host_arithmetic`

- [PORTABLE conv 测试驱动](portable-conv-test-drivers.md)　`FastNumericConversion, s32_to_f32 … NumericConversion, int_to_fe4m3_t_array_4`

- [PORTABLE copy 测试驱动](portable-copy-test-drivers.md)　`SM80_CuTe_Ampere, CooperativeCopy48x48Swizzle … SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzleSlowPathVectorize`

- [PORTABLE gemm 测试驱动（1）](portable-gemm-test-drivers-1.md)　`Array, Float32x4 … NumericConversion, fe5m2_to_f32_array`

- [PORTABLE gemm 测试驱动（2）](portable-gemm-test-drivers-2.md)　`NumericConversion, fe5m2_to_fe4m3_2_elements … SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcr_alpha_fp32`

- [PORTABLE gemm 测试驱动（3）](portable-gemm-test-drivers-3.md)　`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcr_alpha_fp32 … SM50_hgemm, hgemm_nt_128x128x8_32x64x1`

- [PORTABLE gemm 测试驱动（4）](portable-gemm-test-drivers-4.md)　`SM50_hgemm, hgemm_nt_32x128x8_32x64x1 … SM70_CuTe_Volta, CooperativeGemm5_Half_MMA_Predicated`

- [PORTABLE gemm 测试驱动（5）](portable-gemm-test-drivers-5.md)　`SM70_CuTe_Volta, CooperativeGemm5_Half_MMA_Predicated … SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_Transf`

- [PORTABLE gemm 测试驱动（6）](portable-gemm-test-drivers-6.md)　`SM80_CuTe_Ampere, CooperativeGemm8_MixedPrecisionTF32FP32_Transf … bfloat16_t, host_round`

- [PORTABLE gemm 测试驱动（7）](portable-gemm-test-drivers-7.md)　`complex, absolute_value_real_and_imag … uint128_t, host_arithmetic`

- [PORTABLE pipeline 测试驱动](portable-pipeline-test-drivers.md)　`SM90_Verify_OrderedSequence, Depth_2_Length_2 … SM90_Verify_OrderedSequence, Depth_2_Length_5`

- [PORTABLE primitives 测试驱动（1）](portable-primitives-test-drivers-1.md)　`Array, Float32x4 … tfloat32_t, host_round_nearest`

- [PORTABLE primitives 测试驱动（2）](portable-primitives-test-drivers-2.md)　`uint128_t, device_arithmetic … uint128_t, host_arithmetic`

- [PORTABLE reduce 测试驱动](portable-reduce-test-drivers.md)　`TensorReduce, norm_diff_nhwc_f16 … TensorReduce, norm_rowmajor_f32`

<a id="category-4aca1ecbe"></a>

## SM100 测试驱动、类型和控制

- [SM100 gemm 测试驱动](sm100-gemm-test-drivers.md)　`SM100_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_runtime_data … SM100_Device_Gemm_e5m2t_e5m2n_e5m2t_tensorop_2sm_f32_runtime_dat`

<a id="category-b46645ac5"></a>

## SM103 测试驱动、类型和控制

- [SM103 gemm 测试驱动](sm103-gemm-test-drivers.md)　`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32, 256x256x768 … SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32, 512x51`

<a id="category-45f4bbf4a"></a>

## SM120 测试驱动、类型和控制

- [SM120 epilogue 测试驱动](sm120-epilogue-test-drivers.md)　`SM120_Device_Sparse_BlockScaled_Gemm_fe2m1t_fe2m1n_f32n_tensor_o … SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f4, 128x12`

- [SM120 gemm 测试驱动](sm120-gemm-test-drivers.md)　`SM120_Device_Sparse_BlockScaled_Gemm_fe2m1t_fe2m1n_f32n_tensor_o … SM120_Device_Sparse_Gemm_fe5m2t_fe3m2n_f16n_tensor_op_f32, 128x6`

<a id="category-e4b11a75b"></a>

## SM50 测试驱动、类型和控制

- [SM50 gemm 测试驱动](sm50-gemm-test-drivers.md)　`SM50_Dgemm_thread, col_row … SM50_warp_gemm_quaternion_f32_col_row_row, 16x8x8_1x1x1`

<a id="category-ddb2833e3"></a>

## SM60 测试驱动、类型和控制

- [SM60 gemm 测试驱动（1）](sm60-gemm-test-drivers-1.md)　`SM60_Hgemm_thread, col_col_col_16x3x3 … SM60_host_Hgemm_thread, row_row_col_2x2x2`

- [SM60 gemm 测试驱动（2）](sm60-gemm-test-drivers-2.md)　`SM60_host_Hgemm_thread, row_row_col_2x2x2 … SM60_warp_gemm_f16_col_row, 8x4x1_1x1x1`

<a id="category-61a336954"></a>

## SM61 测试驱动、类型和控制

- [SM61 gemm 测试驱动](sm61-gemm-test-drivers.md)　`SM61_Igemm_thread, col_row_1x1x4 … SM61_warp_gemm_int8_col_row, col_row_8x4x8_1x1x4`

<a id="category-85b76dd0b"></a>

## SM80 测试驱动、类型和控制

- [SM80 gemm 测试驱动](sm80-gemm-test-drivers.md)　`SM80_Device_GemmGrouped_scheduler, 64x64x32_32x32x32 … SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32, 128x128x32_64x6`

<a id="category-d37ddd4f8"></a>

## SM90 测试驱动、类型和控制

- [SM90 gemm 测试驱动](sm90-gemm-test-drivers.md)　`SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_f32_align16_blockwis`

<a id="category-2797aa103"></a>

## BLACKWELL 源码中的配置、输入和验收

- [BLACKWELL validation 条件（1）](blackwell-validation-source-conditions-1.md)　`dense_gemm_1 … flash_kda_prefill`

- [BLACKWELL validation 条件（2）](blackwell-validation-source-conditions-2.md)　`flash_kda_prefill … with_byte`

<a id="category-c81fd6164"></a>

## HOPPER 源码中的配置、输入和验收

- [HOPPER validation 条件（1）](hopper-validation-source-conditions-1.md)　`flash_api … tma_load`

- [HOPPER validation 条件（2）](hopper-validation-source-conditions-2.md)　`tma_load … test_batch_ragged_prefill`

- [HOPPER validation 条件（3）](hopper-validation-source-conditions-3.md)　`test_batch_ragged_prefill … test_flash_attn_varlen_output`

- [HOPPER validation 条件（4）](hopper-validation-source-conditions-4.md)　`test_flash_attn_varlen_output … test_single_prefill`

<a id="category-ad8ee0625"></a>

## PORTABLE 源码中的配置、输入和验收

- [PORTABLE validation 条件（1）](portable-validation-source-conditions-1.md)　`mha_fwd_kvcache … gemm`

- [PORTABLE validation 条件（2）](portable-validation-source-conditions-2.md)　`gemm_grouped … compact_xmajor`

- [PORTABLE validation 条件（3）](portable-validation-source-conditions-3.md)　`compact_xmajor … logical_divide`

- [PORTABLE validation 条件（4）](portable-validation-source-conditions-4.md)　`logical_divide … tuple`

- [PORTABLE validation 条件（5）](portable-validation-source-conditions-5.md)　`tuple … epilogue_simt`

- [PORTABLE validation 条件（6）](portable-validation-source-conditions-6.md)　`epilogue_simt … epilogue_tensor_op`

- [PORTABLE validation 条件（7）](portable-validation-source-conditions-7.md)　`epilogue_tensor_op … filter_format_transformer`

- [PORTABLE validation 条件（8）](portable-validation-source-conditions-8.md)　`filter_format_transformer … bfloat16`

- [PORTABLE validation 条件（9）](portable-validation-source-conditions-9.md)　`bfloat16 … int_tuple`

- [PORTABLE validation 条件（10）](portable-validation-source-conditions-10.md)　`int_tuple … array_subbyte`

- [PORTABLE validation 条件（11）](portable-validation-source-conditions-11.md)　`array_subbyte … uint128`

- [PORTABLE validation 条件（12）](portable-validation-source-conditions-12.md)　`uint128 … tensor_ref`

- [PORTABLE validation 条件（13）](portable-validation-source-conditions-13.md)　`tensor_ref … uint128`

- [PORTABLE validation 条件（14）](portable-validation-source-conditions-14.md)　`uint128 … ::TEST`

- [PORTABLE validation 条件（15）](portable-validation-source-conditions-15.md)　`::TEST`

- [PORTABLE validation 条件（16）](portable-validation-source-conditions-16.md)　`::TEST`

- [PORTABLE validation 条件（17）](portable-validation-source-conditions-17.md)　`::TEST`

- [PORTABLE validation 条件（18）](portable-validation-source-conditions-18.md)　`::TEST`

- [PORTABLE validation 条件（19）](portable-validation-source-conditions-19.md)　`::TEST … ::TEST_F`

- [PORTABLE validation 条件（20）](portable-validation-source-conditions-20.md)　`::TEST_F … ::attention_with_kvcache_prefill_fp8_entry`

- [PORTABLE validation 条件（21）](portable-validation-source-conditions-21.md)　`::attention_with_kvcache_prefill_fp8_entry … ::dropout_add_ln_fwd`

- [PORTABLE validation 条件（22）](portable-validation-source-conditions-22.md)　`::dropout_add_ln_fwd … ::fuse_moe_blockwise_entry`

- [PORTABLE validation 条件（23）](portable-validation-source-conditions-23.md)　`::fuse_moe_blockwise_entry … ::group_gemm_fp8_entry`

- [PORTABLE validation 条件（24）](portable-validation-source-conditions-24.md)　`::group_gemm_fp8_entry … ::mha_bwd`

- [PORTABLE validation 条件（25）](portable-validation-source-conditions-25.md)　`::mha_bwd … ::mha_varlen_bwd`

- [PORTABLE validation 条件（26）](portable-validation-source-conditions-26.md)　`::mha_varlen_bwd … ::scaled_fp8_quant_entry`

- [PORTABLE validation 条件（27）](portable-validation-source-conditions-27.md)　`::set_params_alibi … ::test_matrix_coord_operator_multiply_assignment`

- [PORTABLE validation 条件（28）](portable-validation-source-conditions-28.md)　`::test_matrix_coord_operator_multiply_assignment … BatchPrefillWithPagedKVCacheWrapper.__init__`

- [PORTABLE validation 条件（29）](portable-validation-source-conditions-29.md)　`BatchPrefillWithPagedKVCacheWrapper.__init__ … Configuration.configure_cxx`

- [PORTABLE validation 条件（30）](portable-validation-source-conditions-30.md)　`Configuration.configure_deployment … CreateConvOperator3x`

- [PORTABLE validation 条件（31）](portable-validation-source-conditions-31.md)　`CreateConvOperator3x … GemmArguments2x.__init__`

- [PORTABLE validation 条件（32）](portable-validation-source-conditions-32.md)　`GemmArguments2xStreamK.__init__ … GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is`

- [PORTABLE validation 条件（33）](portable-validation-source-conditions-33.md)　`GenerateSM120_Sparse_TensorOp_fp4_UMMA_gemm_with_block_scaled.is … GenerateSM90_TensorOp_fp8_WGMMA_gemm_with_blockwise`

- [PORTABLE validation 条件（34）](portable-validation-source-conditions-34.md)　`GenerateSM90_TensorOp_fp8_WGMMA_gemm_with_blockwise … HostCollectiveEpilogue::initialize`

- [PORTABLE validation 条件（35）](portable-validation-source-conditions-35.md)　`HostCollectiveEpilogue::initialize … InterleavedTestbedConv2d::run`

- [PORTABLE validation 条件（36）](portable-validation-source-conditions-36.md)　`InterleavedTestbedConv2d::run … ReduceSplitKTestbed::run`

- [PORTABLE validation 条件（37）](portable-validation-source-conditions-37.md)　`ReductionArguments.__init__ … TestAPILogging.test_cuda_graph_compatibility`

- [PORTABLE validation 条件（38）](portable-validation-source-conditions-38.md)　`TestAPILogging.test_cuda_graph_compatibility … TestAPILogging.test_level_3_inputs_outputs`

- [PORTABLE validation 条件（39）](portable-validation-source-conditions-39.md)　`TestAPILogging.test_level_3_inputs_outputs … TestBgmvMoeExpand.test_expand_correctness`

- [PORTABLE validation 条件（40）](portable-validation-source-conditions-40.md)　`TestBgmvMoeExpand.test_expand_correctness … TestLogitsPipeVsSamplingOps.test_logits_topk`

- [PORTABLE validation 条件（41）](portable-validation-source-conditions-41.md)　`TestLogitsPipeVsSamplingOps.test_logits_topk … TestNormalizeDimParam.test_positive_integer`

- [PORTABLE validation 条件（42）](portable-validation-source-conditions-42.md)　`TestNormalizeDimParam.test_unsupported_type … TestTransfer::doTransfer`

- [PORTABLE validation 条件（43）](portable-validation-source-conditions-43.md)　`TestTransfer::doTransfer … TestbedConv2d::run`

- [PORTABLE validation 条件（44）](portable-validation-source-conditions-44.md)　`TestbedConv2d::run … TestbedConv3dWithBroadcast::run`

- [PORTABLE validation 条件（45）](portable-validation-source-conditions-45.md)　`TestbedConv3dWithBroadcast::run … TestbedGroupedGemmScheduler::compare_visitors`

- [PORTABLE validation 条件（46）](portable-validation-source-conditions-46.md)　`TestbedGroupedGemmScheduler::compare_visitors … TestbedSplitK::run`

- [PORTABLE validation 条件（47）](portable-validation-source-conditions-47.md)　`TestbedSplitK::run … TupleEmitter.emit`

- [PORTABLE validation 条件（48）](portable-validation-source-conditions-48.md)　`TupleEmitter.emit … _check_group_gemm_fp8_nt_groupwise_problem_size`

- [PORTABLE validation 条件（49）](portable-validation-source-conditions-49.md)　`_check_group_gemm_fp8_nt_groupwise_problem_size … _check_trtllm_gen_mla_shape`

- [PORTABLE validation 条件（50）](portable-validation-source-conditions-50.md)　`_check_trtllm_gen_mla_shape … _normalize_dsv4_sparse_mla_kv_cache`

- [PORTABLE validation 条件（51）](portable-validation-source-conditions-51.md)　`_normalize_dsv4_sparse_mla_kv_cache … _trtllm_batch_decode_sparse_mla_dsv4_sm120`

- [PORTABLE validation 条件（52）](portable-validation-source-conditions-52.md)　`_trtllm_batch_decode_sparse_mla_dsv4_sm120 … checkpointing_ssu`

- [PORTABLE validation 条件（53）](portable-validation-source-conditions-53.md)　`checkpointing_ssu … fp8_blockscale_gemm_sm90`

- [PORTABLE validation 条件（54）](portable-validation-source-conditions-54.md)　`fp8_blockscale_gemm_sm90 … get_batch_prefill_module.paged_run`

- [PORTABLE validation 条件（55）](portable-validation-source-conditions-55.md)　`get_batch_prefill_module.paged_run … is_gemm_op_valid_sm100`

- [PORTABLE validation 条件（56）](portable-validation-source-conditions-56.md)　`is_gemm_op_valid_sm100 … mm_mxfp8`

- [PORTABLE validation 条件（57）](portable-validation-source-conditions-57.md)　`mm_mxfp8 … setup_test_environment`

- [PORTABLE validation 条件（58）](portable-validation-source-conditions-58.md)　`single_prefill_with_kv_cache … test_attention_prefill_sigmoid_bias`

- [PORTABLE validation 条件（59）](portable-validation-source-conditions-59.md)　`test_attention_prefill_sigmoid_bias … test_attn_parallel`

- [PORTABLE validation 条件（60）](portable-validation-source-conditions-60.md)　`test_attn_parallel … test_batch_decode_tensor_cores_cuda_graph`

- [PORTABLE validation 条件（61）](portable-validation-source-conditions-61.md)　`test_batch_decode_tensor_cores_with_fast_plan … test_batch_mla_page_attention`

- [PORTABLE validation 条件（62）](portable-validation-source-conditions-62.md)　`test_batch_mla_page_attention … test_batch_prefill_with_paged_kv_cache_multi_item_scoring`

- [PORTABLE validation 条件（63）](portable-validation-source-conditions-63.md)　`test_batch_prefill_with_paged_kv_cache_multi_item_scoring … test_block_load`

- [PORTABLE validation 条件（64）](portable-validation-source-conditions-64.md)　`test_block_load … test_block_sum_prefix_op`

- [PORTABLE validation 条件（65）](portable-validation-source-conditions-65.md)　`test_block_sum_prefix_op … test_checkpointing_ssu_varlen_mixed_no_checkpoint`

- [PORTABLE validation 条件（66）](portable-validation-source-conditions-66.md)　`test_checkpointing_state_update … test_constructor_from_python_int_float_kernel`

- [PORTABLE validation 条件（67）](portable-validation-source-conditions-67.md)　`test_constructor_from_python_int_float_kernel … test_cudnn_prefill`

- [PORTABLE validation 条件（68）](portable-validation-source-conditions-68.md)　`test_cudnn_prefill … test_decode_pretranspose_pool_noncontiguous_state`

- [PORTABLE validation 条件（69）](portable-validation-source-conditions-69.md)　`test_decode_pretranspose_pool_noncontiguous_state … test_export_compile_commands_no_modules`

- [PORTABLE validation 条件（70）](portable-validation-source-conditions-70.md)　`test_export_compile_commands_output_option … test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state`

- [PORTABLE validation 条件（71）](portable-validation-source-conditions-71.md)　`test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state … test_flash_attn_bwd_transpose`

- [PORTABLE validation 条件（72）](portable-validation-source-conditions-72.md)　`test_flash_attn_bwd_transpose … test_flash_attn_kvcache`

- [PORTABLE validation 条件（73）](portable-validation-source-conditions-73.md)　`test_flash_attn_kvcache … test_flash_attn_qkvpacked`

- [PORTABLE validation 条件（74）](portable-validation-source-conditions-74.md)　`test_flash_attn_qkvpacked … test_flash_attn_varlen_output`

- [PORTABLE validation 条件（75）](portable-validation-source-conditions-75.md)　`test_flash_attn_varlen_output … test_fp8_block_scale_moe_routing_replay`

- [PORTABLE validation 条件（76）](portable-validation-source-conditions-76.md)　`test_fp8_block_scale_moe_routing_replay … test_fused_add_rmsnorm`

- [PORTABLE validation 条件（77）](portable-validation-source-conditions-77.md)　`test_fused_add_rmsnorm … test_gdn_decode_bf16_state_mtp_pool_larger_than_batch`

- [PORTABLE validation 条件（78）](portable-validation-source-conditions-78.md)　`test_gdn_decode_bf16_state_mtp_pool_larger_than_batch … test_gemm_add_varlen_k`

- [PORTABLE validation 条件（79）](portable-validation-source-conditions-79.md)　`test_gemm_add_varlen_k … test_gemm_gated_varlen_m_concat`

- [PORTABLE validation 条件（80）](portable-validation-source-conditions-80.md)　`test_gemm_gated_varlen_m_concat … test_gemm_varlen_m_empty`

- [PORTABLE validation 条件（81）](portable-validation-source-conditions-81.md)　`test_gemm_varlen_m_tma_gather_matches_cpasync … test_int64_indices_sampling`

- [PORTABLE validation 条件（82）](portable-validation-source-conditions-82.md)　`test_int64_indices_sampling … test_merge_tensor_helper`

- [PORTABLE validation 条件（83）](portable-validation-source-conditions-83.md)　`test_merge_tensor_helper … test_mm_mxfp8`

- [PORTABLE validation 条件（84）](portable-validation-source-conditions-84.md)　`test_mm_mxfp8 … test_moe_mxfp8_mxfp4_ndim_padding_safety`

- [PORTABLE validation 条件（85）](portable-validation-source-conditions-85.md)　`test_moe_mxfp8_mxfp4_ndim_padding_safety … test_mxfp8_block_scale_moe_relu2_non_gated`

- [PORTABLE validation 条件（86）](portable-validation-source-conditions-86.md)　`test_mxfp8_grouped_quantize … test_norm`

- [PORTABLE validation 条件（87）](portable-validation-source-conditions-87.md)　`test_norm … test_plugin_should_swallow_classification`

- [PORTABLE validation 条件（88）](portable-validation-source-conditions-88.md)　`test_plugin_should_swallow_classification … test_ragged_transform_algorithms`

- [PORTABLE validation 条件（89）](portable-validation-source-conditions-89.md)　`test_ragged_transform_algorithms … test_rope_norm_store_kv_fp8`

- [PORTABLE validation 条件（90）](portable-validation-source-conditions-90.md)　`test_rope_norm_store_kv_fp8 … test_routing_dtype_flexibility`

- [PORTABLE validation 条件（91）](portable-validation-source-conditions-91.md)　`test_routing_dtype_flexibility … test_single_decode_sliding_window`

- [PORTABLE validation 条件（92）](portable-validation-source-conditions-92.md)　`test_single_decode_sliding_window … test_static_config_flags_live_on_package_init`

- [PORTABLE validation 条件（93）](portable-validation-source-conditions-93.md)　`test_static_special_value_roundtrip … test_top_k_large_k`

- [PORTABLE validation 条件（94）](portable-validation-source-conditions-94.md)　`test_top_k_mask_logits … test_topk_clusters_page_table_transform`

- [PORTABLE validation 条件（95）](portable-validation-source-conditions-95.md)　`test_topk_clusters_page_table_transform … test_trtllm_batch_decode_mla`

- [PORTABLE validation 条件（96）](portable-validation-source-conditions-96.md)　`test_trtllm_batch_decode_mla … test_trtllm_fmha_v2_prefill_chunked_attention`

- [PORTABLE validation 条件（97）](portable-validation-source-conditions-97.md)　`test_trtllm_fmha_v2_prefill_chunked_attention … test_trtllm_ragged_dit_qk_bf16_v_fp8`

- [PORTABLE validation 条件（98）](portable-validation-source-conditions-98.md)　`test_trtllm_ragged_dit_qk_bf16_v_fp8 … test_xqa`

- [PORTABLE validation 条件（99）](portable-validation-source-conditions-99.md)　`test_xqa … trtllm_batch_decode_with_kv_cache`

- [PORTABLE validation 条件（100）](portable-validation-source-conditions-100.md)　`trtllm_batch_decode_with_kv_cache … xqa_batch_decode_with_kv_cache_mla`

<a id="category-d9935fe34"></a>

## SM100 源码中的配置、输入和验收

- [SM100 validation 条件（1）](sm100-validation-source-conditions-1.md)　`sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta … mxf6_mxf6_void_bf16_tn_layout`

- [SM100 validation 条件（2）](sm100-validation-source-conditions-2.md)　`mxf6_mxf6_void_bf16_tn_layout … nvf4_nvf4_bf16_bf16`

- [SM100 validation 条件（3）](sm100-validation-source-conditions-3.md)　`nvf4_nvf4_bf16_bf16 … sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array`

- [SM100 validation 条件（4）](sm100-validation-source-conditions-4.md)　`sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array … sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta`

- [SM100 validation 条件（5）](sm100-validation-source-conditions-5.md)　`sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta … f8_f8_void_f32`

- [SM100 validation 条件（6）](sm100-validation-source-conditions-6.md)　`f8_f8_void_f32 … f6f4_f8_void_f32_tn_layout`

- [SM100 validation 条件（7）](sm100-validation-source-conditions-7.md)　`f6f4_f8_void_f32_tn_layout … sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`

- [SM100 validation 条件（8）](sm100-validation-source-conditions-8.md)　`sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array … sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`

- [SM100 validation 条件（9）](sm100-validation-source-conditions-9.md)　`sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm … sm100_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`

- [SM100 validation 条件（10）](sm100-validation-source-conditions-10.md)　`sm100_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32 … sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fus`

- [SM100 validation 条件（11）](sm100-validation-source-conditions-11.md)　`sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fus … sm100_conv2d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32`

- [SM100 validation 条件（12）](sm100-validation-source-conditions-12.md)　`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32 … sm100_conv3d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32`

- [SM100 validation 条件（13）](sm100-validation-source-conditions-13.md)　`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32 … sm100_conv3d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_stream`

- [SM100 validation 条件（14）](sm100-validation-source-conditions-14.md)　`sm100_conv3d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_stream … sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_stream`

- [SM100 validation 条件（15）](sm100-validation-source-conditions-15.md)　`sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_stream … ::TEST`

- [SM100 validation 条件（16）](sm100-validation-source-conditions-16.md)　`::TEST`

- [SM100 validation 条件（17）](sm100-validation-source-conditions-17.md)　`::TEST`

- [SM100 validation 条件（18）](sm100-validation-source-conditions-18.md)　`::TEST`

- [SM100 validation 条件（19）](sm100-validation-source-conditions-19.md)　`::TEST`

- [SM100 validation 条件（20）](sm100-validation-source-conditions-20.md)　`::TEST`

- [SM100 validation 条件（21）](sm100-validation-source-conditions-21.md)　`::TEST`

- [SM100 validation 条件（22）](sm100-validation-source-conditions-22.md)　`::TEST`

- [SM100 validation 条件（23）](sm100-validation-source-conditions-23.md)　`::TEST`

- [SM100 validation 条件（24）](sm100-validation-source-conditions-24.md)　`::TEST`

- [SM100 validation 条件（25）](sm100-validation-source-conditions-25.md)　`::TEST`

- [SM100 validation 条件（26）](sm100-validation-source-conditions-26.md)　`::TEST`

- [SM100 validation 条件（27）](sm100-validation-source-conditions-27.md)　`::TEST`

- [SM100 validation 条件（28）](sm100-validation-source-conditions-28.md)　`::TEST … ::groupwise_test`

- [SM100 validation 条件（29）](sm100-validation-source-conditions-29.md)　`::groupwise_test … check_determinism`

- [SM100 validation 条件（30）](sm100-validation-source-conditions-30.md)　`chunk_gated_delta_rule_fwd_h … test_tgv_gemm_sm100_reference_correctness`

<a id="category-7a94cf2df"></a>

## SM103 源码中的配置、输入和验收

- [SM103 validation 条件](sm103-validation-source-conditions.md)　`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm … Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_blockscaled`

<a id="category-261ba1053"></a>

## SM120 源码中的配置、输入和验收

- [SM120 validation 条件（1）](sm120-validation-source-conditions-1.md)　`sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion … DenseGemmKernel.can_implement`

- [SM120 validation 条件（2）](sm120-validation-source-conditions-2.md)　`DenseGemmKernel.can_implement … SM120_SPARSE_16x8x64_TN_VS〈float_e2m1_t, float_e2m1_t, float, fl`

- [SM120 validation 条件（3）](sm120-validation-source-conditions-3.md)　`SM120_SPARSE_16x8x64_TN_VS〈float_e2m1_t, float_e2m1_t, float, fl … dummy`

- [SM120 validation 条件（4）](sm120-validation-source-conditions-4.md)　`dummy`

- [SM120 validation 条件（5）](sm120-validation-source-conditions-5.md)　`dummy … validate_config`

<a id="category-ba699996b"></a>

## SM50 源码中的配置、输入和验收

- [SM50 validation 条件（1）](sm50-validation-source-conditions-1.md)　`conv2d_dgrad_implicit_gemm_cf32nhwc_cf32nhwc_cf32nhwc_simt_f32_s … simt_cgemm_nn_sm50`

- [SM50 validation 条件（2）](sm50-validation-source-conditions-2.md)　`simt_cgemm_nn_sm50 … simt_cgemm_tn_sm50`

- [SM50 validation 条件（3）](sm50-validation-source-conditions-3.md)　`simt_cgemm_tn_sm50 … simt_cgemm_tt_sm50`

- [SM50 validation 条件（4）](sm50-validation-source-conditions-4.md)　`simt_cgemm_tt_sm50 … simt_dgemm_nt_sm50`

- [SM50 validation 条件（5）](sm50-validation-source-conditions-5.md)　`simt_dgemm_nt_sm50 … simt_dgemm_tn_sm50`

- [SM50 validation 条件（6）](sm50-validation-source-conditions-6.md)　`simt_dgemm_tn_sm50 … simt_hgemm_nn_sm50`

- [SM50 validation 条件（7）](sm50-validation-source-conditions-7.md)　`simt_hgemm_nn_sm50`

- [SM50 validation 条件（8）](sm50-validation-source-conditions-8.md)　`simt_hgemm_nn_sm50 … simt_hgemm_nt_sm50`

- [SM50 validation 条件（9）](sm50-validation-source-conditions-9.md)　`simt_hgemm_nt_sm50 … simt_hgemm_tn_sm50`

- [SM50 validation 条件（10）](sm50-validation-source-conditions-10.md)　`simt_hgemm_tn_sm50`

- [SM50 validation 条件（11）](sm50-validation-source-conditions-11.md)　`simt_hgemm_tn_sm50 … simt_hgemm_tt_sm50`

- [SM50 validation 条件（12）](sm50-validation-source-conditions-12.md)　`simt_hgemm_tt_sm50 … simt_igemm_nn_sm50`

- [SM50 validation 条件（13）](sm50-validation-source-conditions-13.md)　`simt_igemm_nn_sm50 … simt_igemm_nt_sm50`

- [SM50 validation 条件（14）](sm50-validation-source-conditions-14.md)　`simt_igemm_nt_sm50 … simt_igemm_tn_sm50`

- [SM50 validation 条件（15）](sm50-validation-source-conditions-15.md)　`simt_igemm_tn_sm50 … simt_igemm_tt_sm50`

- [SM50 validation 条件（16）](sm50-validation-source-conditions-16.md)　`simt_igemm_tt_sm50`

- [SM50 validation 条件（17）](sm50-validation-source-conditions-17.md)　`simt_igemm_tt_sm50 … simt_sgemm_nn_sm50`

- [SM50 validation 条件（18）](sm50-validation-source-conditions-18.md)　`simt_sgemm_nn_sm50 … simt_sgemm_nt_sm50`

- [SM50 validation 条件（19）](sm50-validation-source-conditions-19.md)　`simt_sgemm_nt_sm50 … simt_sgemm_tn_sm50`

- [SM50 validation 条件（20）](sm50-validation-source-conditions-20.md)　`simt_sgemm_tn_sm50 … simt_sgemm_tt_sm50`

- [SM50 validation 条件（21）](sm50-validation-source-conditions-21.md)　`simt_sgemm_tt_sm50 … simt_zgemm_nt_sm50`

- [SM50 validation 条件（22）](sm50-validation-source-conditions-22.md)　`simt_zgemm_nt_sm50 … simt_zgemm_tt_sm50`

- [SM50 validation 条件（23）](sm50-validation-source-conditions-23.md)　`simt_zgemm_tt_sm50 … simt_qgemm_nn_sm50`

- [SM50 validation 条件（24）](sm50-validation-source-conditions-24.md)　`simt_qgemm_nn_sm50 … simt_qgemm_tn_sm50`

- [SM50 validation 条件（25）](sm50-validation-source-conditions-25.md)　`simt_qgemm_tn_sm50 … simt_qgemm_tt_sm50`

<a id="category-e7eab413f"></a>

## SM60 源码中的配置、输入和验收

- [SM60 validation 条件](sm60-validation-source-conditions.md)　`epilogue_simt_sm60 … depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc`

<a id="category-df7403e40"></a>

## SM61 源码中的配置、输入和验收

- [SM61 validation 条件](sm61-validation-source-conditions.md)　`epilogue_simt_sm61 … simt_int8_igemm_sm61_perf`

<a id="category-2d0674909"></a>

## SM70 源码中的配置、输入和验收

- [SM70 validation 条件（1）](sm70-validation-source-conditions-1.md)　`epilogue_wmma_tensor_op_sm70 … gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70`

- [SM70 validation 条件（2）](sm70-validation-source-conditions-2.md)　`gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70 … gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70`

- [SM70 validation 条件（3）](sm70-validation-source-conditions-3.md)　`gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70 … gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70`

- [SM70 validation 条件（4）](sm70-validation-source-conditions-4.md)　`gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70 … gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70`

- [SM70 validation 条件（5）](sm70-validation-source-conditions-5.md)　`gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70 … gemm_planar_complex_s884_tn`

<a id="category-98e409998"></a>

## SM72 源码中的配置、输入和验收

- [SM72 validation 条件](sm72-validation-source-conditions.md)　`gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72 … gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72`

<a id="category-14216d3a2"></a>

## SM75 源码中的配置、输入和验收

- [SM75 validation 条件（1）](sm75-validation-source-conditions-1.md)　`conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_ … gemm_f16n_f16n_f16t_tensor_op_f32_sm75`

- [SM75 validation 条件（2）](sm75-validation-source-conditions-2.md)　`gemm_f16n_f16n_f16t_tensor_op_f32_sm75 … gemm_f16t_f16n_f16t_tensor_op_f16_sm75`

- [SM75 validation 条件（3）](sm75-validation-source-conditions-3.md)　`gemm_f16t_f16n_f16t_tensor_op_f16_sm75 … gemm_s4t_s4n_s32t_tensor_op_s32_sm75`

- [SM75 validation 条件（4）](sm75-validation-source-conditions-4.md)　`gemm_s4t_s4n_s32t_tensor_op_s32_sm75 … gemm_b1t_b1n_s32n_tensor_op_s32_sm75`

- [SM75 validation 条件（5）](sm75-validation-source-conditions-5.md)　`gemm_b1t_b1n_s32n_tensor_op_s32_sm75 … gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75`

- [SM75 validation 条件（6）](sm75-validation-source-conditions-6.md)　`gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75 … gemm_planar_complex_s1688_tn`

<a id="category-4df04178c"></a>

## SM80 源码中的配置、输入和验收

- [SM80 validation 条件（1）](sm80-validation-source-conditions-1.md)　`conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_ … syr2k_cf64n_cf64t_tensor_op_f64_grouped_sm80`

- [SM80 validation 条件（2）](sm80-validation-source-conditions-2.md)　`syr2k_cf64n_cf64t_tensor_op_f64_grouped_sm80 … conv2d_dgrad_implicit_gemm_f32nhwc_f32nhwc_f32nhwc_simt_f32_sm80`

- [SM80 validation 条件（3）](sm80-validation-source-conditions-3.md)　`conv2d_dgrad_implicit_gemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f … deconv2d_implicit_gemm_f32nhwc_f32nhwc_f32nhwc_simt_f32_sm80`

- [SM80 validation 条件（4）](sm80-validation-source-conditions-4.md)　`conv2d_fprop_with_broadcast_simt_sm80 … sm80_gemm_f64_f64_f64_simt`

- [SM80 validation 条件（5）](sm80-validation-source-conditions-5.md)　`sm80_gemm_f64_f64_f64_simt … gemm_f16n_f16n_f16t_tensor_op_f32_sm80`

- [SM80 validation 条件（6）](sm80-validation-source-conditions-6.md)　`gemm_f16n_f16n_f16t_tensor_op_f32_sm80 … gemm_f16n_f16t_f16t_tensor_op_f16_sm80`

- [SM80 validation 条件（7）](sm80-validation-source-conditions-7.md)　`gemm_f16n_f16t_f16t_tensor_op_f16_sm80 … gemm_f16t_f16n_f16t_tensor_op_f16_sm80`

- [SM80 validation 条件（8）](sm80-validation-source-conditions-8.md)　`gemm_f16t_f16n_f16t_tensor_op_f16_sm80 … gemm_f16t_f16t_f32n_tensor_op_f32_sm80`

- [SM80 validation 条件（9）](sm80-validation-source-conditions-9.md)　`gemm_f16t_f16t_f32n_tensor_op_f32_sm80 … gemm_s4t_s4n_s32n_tensor_op_s32_sm80`

- [SM80 validation 条件（10）](sm80-validation-source-conditions-10.md)　`gemm_s4t_s4n_s32n_tensor_op_s32_sm80 … gemm_s8t_s8n_s32t_tensor_op_s32_sm80`

- [SM80 validation 条件（11）](sm80-validation-source-conditions-11.md)　`gemm_s8t_s8n_s32t_tensor_op_s32_sm80 … gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80`

- [SM80 validation 条件（12）](sm80-validation-source-conditions-12.md)　`gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80 … gemm_b1t_b1n_s32n_tensor_op_s32_sm80`

- [SM80 validation 条件（13）](sm80-validation-source-conditions-13.md)　`gemm_b1t_b1n_s32n_tensor_op_s32_sm80 … gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80`

- [SM80 validation 条件（14）](sm80-validation-source-conditions-14.md)　`gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80 … gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80`

- [SM80 validation 条件（15）](sm80-validation-source-conditions-15.md)　`gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80 … syr2k_cf64n_cf64n_tensor_op_f64_sm80`

- [SM80 validation 条件（16）](sm80-validation-source-conditions-16.md)　`syr2k_cf64n_cf64t_tensor_op_f64_sm80 … syrk_f32n_f32t_tensor_op_fast_f32_sm80`

- [SM80 validation 条件（17）](sm80-validation-source-conditions-17.md)　`syrk_f32n_f32t_tensor_op_fast_f32_sm80 … syrk_tf32n_f32t_tensor_op_f32_sm80`

- [SM80 validation 条件（18）](sm80-validation-source-conditions-18.md)　`syrk_tf32n_f32t_tensor_op_f32_sm80 … gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80`

- [SM80 validation 条件（19）](sm80-validation-source-conditions-19.md)　`gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80 … gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80`

- [SM80 validation 条件（20）](sm80-validation-source-conditions-20.md)　`gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80 … gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80`

- [SM80 validation 条件（21）](sm80-validation-source-conditions-21.md)　`gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80 … gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80`

- [SM80 validation 条件（22）](sm80-validation-source-conditions-22.md)　`gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80 … symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80`

- [SM80 validation 条件（23）](sm80-validation-source-conditions-23.md)　`symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80 … symm_f64n_f64t_tensor_op_f64_rs_sm80`

- [SM80 validation 条件（24）](sm80-validation-source-conditions-24.md)　`symm_f64t_f64n_tensor_op_f64_ls_sm80 … trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80`

- [SM80 validation 条件（25）](sm80-validation-source-conditions-25.md)　`trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80 … trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80`

- [SM80 validation 条件（26）](sm80-validation-source-conditions-26.md)　`trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80 … trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80`

- [SM80 validation 条件（27）](sm80-validation-source-conditions-27.md)　`trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80 … gemm_s4t_s4n_s4n_tensor_op_s32_sm80`

- [SM80 validation 条件（28）](sm80-validation-source-conditions-28.md)　`gemm_s4t_s4n_s4n_tensor_op_s32_sm80 … gemm_s8n_s8t_s8n_tensor_op_s32_sm80`

- [SM80 validation 条件（29）](sm80-validation-source-conditions-29.md)　`gemm_s8n_s8t_s8n_tensor_op_s32_sm80 … gemm_s8t_s8n_s8t_tensor_op_s32_sm80`

- [SM80 validation 条件（30）](sm80-validation-source-conditions-30.md)　`gemm_s8t_s8n_s8t_tensor_op_s32_sm80 … gemm_planar_complex_f16_s16816_hc`

- [SM80 validation 条件（31）](sm80-validation-source-conditions-31.md)　`gemm_planar_complex_f16_s16816_nt … gemm_planar_complex_s16816_tn`

<a id="category-e089fb2dc"></a>

## SM89 源码中的配置、输入和验收

- [SM89 validation 条件（1）](sm89-validation-source-conditions-1.md)　`conv2d_fprop_implicit_gemm_f8nhwc_f8nhwc_f8nhwc_tensor_op_f16_sm … gemm_f8t_f8n_f32t_tensor_op_f32_sm89`

- [SM89 validation 条件（2）](sm89-validation-source-conditions-2.md)　`gemm_f8t_f8n_f32t_tensor_op_f32_sm89 … gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89`

<a id="category-907c823e8"></a>

## SM90 源码中的配置、输入和验收

- [SM90 validation 条件（1）](sm90-validation-source-conditions-1.md)　`kda_sm90 … sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_coop`

- [SM90 validation 条件（2）](sm90-validation-source-conditions-2.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_coop … sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`

- [SM90 validation 条件（3）](sm90-validation-source-conditions-3.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array … sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`

- [SM90 validation 条件（4）](sm90-validation-source-conditions-4.md)　`sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16 … sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`

- [SM90 validation 条件（5）](sm90-validation-source-conditions-5.md)　`sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16 … sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`

- [SM90 validation 条件（6）](sm90-validation-source-conditions-6.md)　`sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32 … sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`

- [SM90 validation 条件（7）](sm90-validation-source-conditions-7.md)　`sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32 … sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized`

- [SM90 validation 条件（8）](sm90-validation-source-conditions-8.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized … sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k`

- [SM90 validation 条件（9）](sm90-validation-source-conditions-9.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k … sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_coope`

- [SM90 validation 条件（10）](sm90-validation-source-conditions-10.md)　`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_coope … sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized`

- [SM90 validation 条件（11）](sm90-validation-source-conditions-11.md)　`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized … sm90_gemm_f32_f32_f32_tensor_op_f32`

- [SM90 validation 条件（12）](sm90-validation-source-conditions-12.md)　`sm90_gemm_f32_f32_f32_tensor_op_f32 … sm90_gemm_tf32_tf32_f32_tensor_op_f32`

- [SM90 validation 条件（13）](sm90-validation-source-conditions-13.md)　`sm90_gemm_tf32_tf32_f32_tensor_op_f32 … sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooper`

- [SM90 validation 条件（14）](sm90-validation-source-conditions-14.md)　`sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooper … gemm_f64t_f64n_f64t_tensor_op_f64_sm90`

- [SM90 validation 条件（15）](sm90-validation-source-conditions-15.md)　`gemm_f64t_f64n_f64t_tensor_op_f64_sm90 … sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast`

- [SM90 validation 条件（16）](sm90-validation-source-conditions-16.md)　`sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast … ::store`

- [SM90 validation 条件（17）](sm90-validation-source-conditions-17.md)　`::testEVTAuxStoreWithoutD … cp_delta_rule_mn_precompute_dsl_sm90`

- [SM90 validation 条件（18）](sm90-validation-source-conditions-18.md)　`cp_delta_rule_mn_precompute_dsl_sm90 … is_tile_desc_valid`

- [SM90 validation 条件（19）](sm90-validation-source-conditions-19.md)　`is_tile_desc_valid … test`

<a id="category-294a2096a"></a>

## HOPPER 算法的实际操作数

- [HOPPER reference · cuda-cpp](hopper-reference-additional-operands.md)　`EfficienctMultiHeadAttention.__init__ … test_export_model`

<a id="category-48e870b2a"></a>

## PORTABLE 算法的实际操作数

- [PORTABLE reference · cute-dsl](../cute-dsl/portable-reference-additional-operands.md)　`assert_aliased … test_trace_json_payload_scales_times_by_one_thousandth`

- [PORTABLE reference · cuda-cpp（1）](portable-reference-additional-operands-1.md)　`测试断言要求 torch.equal(tensor_D, tensor_D_ref) … _reduce`

- [PORTABLE reference · cuda-cpp（2）](portable-reference-additional-operands-2.md)　`_reduce … initialize_block_scaled_gemm_reference_operations_mixed8bitsa`

- [PORTABLE reference · cuda-cpp（3）](portable-reference-additional-operands-3.md)　`initialize_block_scaled_gemm_reference_operations_mixed8bitsa … initialize_gemm_reference_operations_e4m3a_e5m2out`

- [PORTABLE reference · cuda-cpp（4）](portable-reference-additional-operands-4.md)　`initialize_gemm_reference_operations_e4m3a_e5m2out … initialize_gemm_reference_operations_f4_f8_f32`

- [PORTABLE reference · cuda-cpp（5）](portable-reference-additional-operands-5.md)　`initialize_gemm_reference_operations_f4_f8_f32 … initialize_gemm_reference_operations_f8_f4_f32`

- [PORTABLE reference · cuda-cpp（6）](portable-reference-additional-operands-6.md)　`initialize_gemm_reference_operations_f8_f4_f32 … initialize_gemm_reference_operations_s8_s8_s32`

- [PORTABLE reference · cuda-cpp（7）](portable-reference-additional-operands-7.md)　`initialize_gemm_reference_operations_s8_s8_s32 … test_dict_init_nested_struct`

- [PORTABLE reference · cuda-cpp（8）](portable-reference-additional-operands-8.md)　`test_dict_init_per_field … test_mla_paged_fi_trace`

- [PORTABLE reference · cuda-cpp（9）](portable-reference-additional-operands-9.md)　`test_mla_paged_fi_trace … test_usecase_llama31_decode_step`

- [PORTABLE reference · cuda-cpp（10）](portable-reference-additional-operands-10.md)　`test_usecase_llama31_decode_step … xqa`

[返回CUDA 的数据路径、启动配置与验收 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
