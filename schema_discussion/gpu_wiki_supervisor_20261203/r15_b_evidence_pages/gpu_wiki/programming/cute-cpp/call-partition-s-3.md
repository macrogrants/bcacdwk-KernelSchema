# partition_S · 调用时的参数与作用域（3）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7c20291e6c500a"></a> `ConsumerStoreCallbacks`：源 tensor为 `sMean`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 462 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L462)

<a id="args-02d109c93da5af"></a> `CopyOpT2R`：源 tensor为 `accumulators`。 [sm100_tile_scheduler_stream_k.hpp 第 965 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L965)

<a id="args-8c4a2add662c4f"></a> `DstTensor`：源 tensor为 `tOcV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L244)

<a id="args-82cdda5c88538e"></a> `DstTensor`：源 tensor为 `tOgV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L243)

<a id="args-8a443801be71bd"></a> `DstTensor`：源 tensor为 `tScK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L215)

<a id="args-264db72b9f1801"></a> `DstTensor`：源 tensor为 `tScQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L160)

<a id="args-cbc3ca623955a6"></a> `DstTensor`：源 tensor为 `tSgK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L214)

<a id="args-ca81ce2b20de33"></a> `DstTensor`：源 tensor为 `tSgQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L159)

<a id="args-15503ff6e01e0a"></a> `EpilogueTile`：源 tensor为 `tAcc_epi`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 1192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1192)

<a id="args-ff953ee1004f4c"></a> `FragmentC_1`：源 tensor为 `tIntra`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1035 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1035)

<a id="args-db31388c5f6b51"></a> `FragmentC_1`：源 tensor为 `tQ`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1041 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1041)

<a id="args-6a263eb4abb180"></a> `FrgLayout`：源 tensor为 `sD`。 [epilogue_moe_finalize.hpp 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L297)

<a id="args-bbd82e16b3e7fe"></a> `FrgTensorC`：源 tensor为 `as_position_independent_swizzle_tensor(sA)`。 [sm120_mma_tma.hpp 第 478 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L478)

<a id="args-87a2ed8182d604"></a> `FrgTensorC`：源 tensor为 `as_position_independent_swizzle_tensor(sB)`。 [sm120_mma_tma.hpp 第 484 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L484)

<a id="args-fcef4a34aeb3b1"></a> `FrgTensorC`：源 tensor为 `as_position_independent_swizzle_tensor(sSFA)`。 [sm120_blockscaled_mma_tma.hpp 第 756 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L756)

<a id="args-2812c9448d1458"></a> `FrgTensorC`：源 tensor为 `as_position_independent_swizzle_tensor(sSFB)`。 [sm120_blockscaled_mma_tma.hpp 第 766 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L766)

<a id="args-523f29fca687ae"></a> `FrgTensorC`：源 tensor为 `gS`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1113 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1113)

<a id="args-7101d31e1a707c"></a> `FrgTensorC`：源 tensor为 `gZ`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1124 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1124)

<a id="args-68025889acf7cf"></a> `FrgTensorC`：源 tensor为 `sA`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 568 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L568)

<a id="args-f06b0e20b45aae"></a> `FrgTensorC`：源 tensor为 `sE`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L562)

<a id="args-68b569e6147747"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `cInput`。 [fused_moe_kernel_routine.cuh 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L176)

<a id="args-b73149dbb7b362"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `gInput`。 [fused_moe_kernel_routine.cuh 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L157)

<a id="args-d0f7aaafc4574d"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `gfc1`。 [fused_moe_kernel_routine.cuh 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L159)

<a id="args-ba57ca5a70a6ca"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `gfc1g`。 [fused_moe_kernel_routine.cuh 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L161)

<a id="args-a5a3d3a36a4b0f"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `sInput`。 [fused_moe_kernel_routine.cuh 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L242)

<a id="args-99c7ba648a9d94"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `sO`。 [fused_moe_kernel_routine.cuh 第 432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L432)

<a id="args-d35b8259242e7b"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `sfc1_gate_weight`。 [fused_moe_kernel_routine.cuh 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L252)

<a id="args-9175398c4effeb"></a> `Fused_Moe_Kernel_routine_sm80`：源 tensor为 `sfc1_weight`。 [fused_moe_kernel_routine.cuh 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L249)

<a id="args-37091f2a7b5021"></a> `FusionTensorMaps`：源 tensor为 `flat_divide(cD_mn, EpilogueTile{})`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 781 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L781)

<a id="args-c5b7fbc95e5e06"></a> `FusionTensorMaps`：源 tensor为 `gC_epi`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L531)

<a id="args-874f0f7e122ba1"></a> `FusionTensorMaps`：源 tensor为 `sC_epi`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 760 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L760)

<a id="args-78eed99e362d4c"></a> `FusionTensorMaps`：源 tensor为 `sD_epi`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 748 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L748)

<a id="args-36ab740244a5d2"></a> `GTensorA`：源 tensor为 `tensor_input`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1125)

<a id="args-e60b9b8bc6a6ea"></a> `GTensorA`：源 tensor为 `tensor_input2x`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1111)

<a id="args-2f63a151f1c510"></a> `GTensorB`：源 tensor为 `tensor_input`。 [sm100_mma_warpspecialized_emulated.hpp 第 756 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L756)

<a id="args-773d4c222ee16f"></a> `GTensorB`：源 tensor为 `tensor_input2x`。 [sm100_mma_warpspecialized_emulated.hpp 第 746 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L746)

<a id="args-bcdc2a6107ae57"></a> `Gather`：源 tensor为 `sO`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 2068 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2068)

<a id="args-822fad9b97b421"></a> `Gather`：源 tensor为 `tAcc`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1678)

<a id="args-a10946f2362026"></a> `Gather`：源 tensor为 `tOgCLT`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1035 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1035)

<a id="args-a11597d89ce807"></a> `Gather`：源 tensor为 `tSgCL`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1033 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1033)

<a id="args-fe2c1f0d20550e"></a> `Gather`：源 tensor为 `tSgKR`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1034 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1034)

<a id="args-3b5298b8438f4f"></a> `Gather`：源 tensor为 `tSgQL`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 985 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L985)

<a id="args-335f61ce47e23c"></a> `Gather`：源 tensor为 `tSgQR`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 986 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L986)

<a id="args-53e41666384f3b"></a> `KLoader`：源 tensor为 `gDS`。 [load_k.cuh 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L112)

<a id="args-e0db2aa4434fce"></a> `KLoader`：源 tensor为 `gK`。 [load_k.cuh 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L104)

<a id="args-19995f387480ad"></a> `KLoader`：源 tensor为 `gSFK`。 [load_k.cuh 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L108)

<a id="args-5ead4ea363d170"></a> `KTileIterator`：源 tensor为 `cA`。 [sm100_mma_cpasync_warpspecialized.hpp 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L446)

<a id="args-699b2322e47fa6"></a> `KTileIterator`：源 tensor为 `cB`。 [sm100_mma_cpasync_warpspecialized.hpp 第 447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L447)

<a id="args-075f07a1d94c68"></a> `KTileIterator`：源 tensor为 `cE_mk`。 [sm120_sparse_mma_tma.hpp 第 699 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L699)

<a id="args-c310ddf3946f2e"></a> `KTileIterator`：源 tensor为 `cSFA`。 [sm120_mma_tma_blockwise_scaling.hpp 第 465 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L465)

<a id="args-de0bf73092d4dc"></a> `KTileIterator`：源 tensor为 `cSFA_k`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 654 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L654)

<a id="args-5ba0576f9cbe1e"></a> `KTileIterator`：源 tensor为 `cSFB`。 [sm120_mma_tma_blockwise_scaling.hpp 第 469 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L469)

<a id="args-7e62d28f97636e"></a> `KTileIterator`：源 tensor为 `cSFB_k`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 658 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L658)

<a id="args-5c49c816906c3b"></a> `KTileIterator`：源 tensor为 `cScaleA`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 425 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L425)

<a id="args-79314185fbd58b"></a> `KTileIterator`：源 tensor为 `cScaleB`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 429 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L429)

<a id="args-9306c00f0c91c9"></a> `KTileIterator`：源 tensor为 `gA`。 [sm120_mma_tma.hpp 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L373)

<a id="args-dff619e13dd136"></a> `KTileIterator`：源 tensor为 `gB`。 [sm120_mma_tma.hpp 第 376 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L376)

<a id="args-c268dc5a8abeb4"></a> `KTileIterator`：源 tensor为 `gE`。 [sm120_sparse_mma_tma.hpp 第 521 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L521)

<a id="args-36186b87da0eb9"></a> `KTileIterator`：源 tensor为 `gE_mkl`。 [sm120_sparse_mma_tma.hpp 第 674 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L674)

<a id="args-fae712dc9502ac"></a> `KTileIterator`：源 tensor为 `gSFA`。 [sm120_blockscaled_mma_tma.hpp 第 657 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L657)

<a id="args-a4b89514addf43"></a> `KTileIterator`：源 tensor为 `gSFA_k`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L653)

<a id="args-785d3edbc58c8d"></a> `KTileIterator`：源 tensor为 `gSFA_k_compact`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 936 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L936)

<a id="args-1649642e1b79ce"></a> `KTileIterator`：源 tensor为 `gSFB`。 [sm120_blockscaled_mma_tma.hpp 第 660 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L660)

<a id="args-e3b04d9ce34772"></a> `KTileIterator`：源 tensor为 `gSFB_k`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 657 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L657)

<a id="args-94353f4c3702ad"></a> `KTileIterator`：源 tensor为 `gSFB_k_compact`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 941 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L941)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
