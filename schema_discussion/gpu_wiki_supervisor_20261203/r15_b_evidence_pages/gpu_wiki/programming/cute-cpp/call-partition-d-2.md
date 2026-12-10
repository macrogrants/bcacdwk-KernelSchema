# partition_D · 调用时的参数与作用域（2）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-894fa0d0a8c35c"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `sO`。 [sm89_fp8_gemm_1d1d.cuh 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L137)

<a id="args-6f5268f2e19d66"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `sSFA`。 [sm89_fp8_gemm_1d1d.cuh 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L225)

<a id="args-bb441746892c33"></a> `AdaBlockwiseGemmKernel`：目标 tensor为 `sSFB`。 [sm89_fp8_gemm_1d1d.cuh 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L227)

<a id="args-931f3ae9ca22ae"></a> `Alpha`：目标 tensor为 `sA`。 [sgemm_2.cu 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L111)

<a id="args-eca5e92dedc56e"></a> `Alpha`：目标 tensor为 `sA_`。 [wgmma_sm90.cu 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L120)

<a id="args-5eec7ac62a9c7d"></a> `Alpha`：目标 tensor为 `sB`。 [sgemm_2.cu 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L117)

<a id="args-c538354528267c"></a> `Alpha`：目标 tensor为 `sB_`。 [wgmma_sm90.cu 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L125)

<a id="args-fb5453b59be8b0"></a> `Alpha`：目标 tensor为 `sC_epi`。 [05_mma_tma_epi_sm100.cu 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L415)

<a id="args-c4b5bafe3bc3e8"></a> `Alpha`：目标 tensor为 `sD_epi`。 [05_mma_tma_epi_sm100.cu 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L416)

<a id="args-bbfea0fadd05a1"></a> `Alpha`：目标 tensor为 `tCgC`。 [01_mma_sm100.cu 第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L306)

<a id="args-c2a017ea1ab0e4"></a> `Alpha`：目标 tensor为 `tCgD`。 [01_mma_sm100.cu 第 312 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L312)

<a id="args-1e79c59a34927e"></a> `AmpereUnpredicatedFprop`：目标 tensor为 `gC`。 [ampere_conv_kernel.h 第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L251)

<a id="args-cc620b8f45db0d"></a> `AmpereUnpredicatedFprop`：目标 tensor为 `sC`。 [ampere_conv_kernel.h 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L243)

<a id="args-39641ed649848d"></a> `Arguments`：目标 tensor为 `gC`。 [naive_ws_hgemm_sm8x.cu 第 313 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L313)

<a id="args-b1f09cd99efdfc"></a> `Arguments`：目标 tensor为 `sA`。 [naive_ws_hgemm_sm8x.cu 第 179 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L179)

<a id="args-06e4c4feb78462"></a> `Arguments`：目标 tensor为 `sB`。 [naive_ws_hgemm_sm8x.cu 第 184 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L184)

<a id="args-38f0c54f6b3c41"></a> `Arguments`：目标 tensor为 `sC`。 [naive_ws_hgemm_sm8x.cu 第 305 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L305)

<a id="args-1c8f09cd91cd84"></a> `CollectiveEpilogue`：目标 tensor为 `sO`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 1122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L1122)

<a id="args-6fd508a7ed63af"></a> `CollectiveEpilogue`：目标 tensor为 `tScS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 937 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L937)

<a id="args-d06514a3437fc7"></a> `CollectiveInverse`：目标 tensor为 `sO`。 [collective_inverse.hpp 第 1006 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1006)

<a id="args-6f6c10b104eb16"></a> `CollectiveInverse`：目标 tensor为 `sO_m_bcast`。 [collective_inverse.hpp 第 922 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L922)

<a id="args-194005cf5e13e5"></a> `CollectiveInverseTF32`：目标 tensor为 `sO`。 [collective_inverse.hpp 第 532 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L532)

<a id="args-3dbfb0d812e6ca"></a> `CollectiveInverseTF32`：目标 tensor为 `sO_m_bcast`。 [collective_inverse.hpp 第 411 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L411)

<a id="args-b116df8d2cbddf"></a> `CollectiveLoadTma`：目标 tensor为 `s`。 [fmha_collective_load.hpp 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L112)

<a id="args-a89ef3d6933c8d"></a> `CollectiveLoadVector`：目标 tensor为 `s`。 [load_predicated.hpp 第 139 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L139)

<a id="args-d764dbabdced1a"></a> `ConsumerStoreCallbacks`：目标 tensor为 `cD_epi`。 [sm90_visitor_scatter.hpp 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L333)

<a id="args-5a75995cefa4d3"></a> `ConsumerStoreCallbacks`：目标 tensor为 `gAux_epi`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 310 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L310)

<a id="args-4cf77a5cbe37b0"></a> `ConsumerStoreCallbacks`：目标 tensor为 `gOut_epi`。 [sm90_visitor_scatter.hpp 第 332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L332)

<a id="args-8f5a80843ab054"></a> `ConsumerStoreCallbacks`：目标 tensor为 `sAux_epi`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L306)

<a id="args-b1a3bf7a837d88"></a> `ConsumerStoreCallbacks`：目标 tensor为 `sOut`。 [sm90_visitor_scatter.hpp 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L189)

<a id="args-12e1290e13b42e"></a> `ConsumerStoreCallbacks`：目标 tensor为 `sRow`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1595 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1595)

<a id="args-552147f3bed23e"></a> `CopyOpT2R`：目标 tensor为 `dummy_gmem_buffer`。 [sm100_tile_scheduler_stream_k.hpp 第 966 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L966)

<a id="args-69c0edadb70854"></a> `DstTensor`：目标 tensor为 `sK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L213)

<a id="args-18dbb4ec5f4e89"></a> `DstTensor`：目标 tensor为 `sQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L158)

<a id="args-c26c1e21997fdc"></a> `DstTensor`：目标 tensor为 `sV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L242)

<a id="args-f860ac0144a169"></a> `EpilogueTile`：目标 tensor为 `acc_ident_epi`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 1144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1144)

<a id="args-fac730d81dbf51"></a> `EpilogueTile`：目标 tensor为 `sSFA_epi`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 1146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1146)

<a id="args-7041c1fe6b81bd"></a> `EpilogueTile`：目标 tensor为 `sSFB_epi`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 1147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1147)

<a id="args-a614dfdd657604"></a> `FragmentC_1`：目标 tensor为 `coord_tensor`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1059 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1059)

<a id="args-305ca79192d2db"></a> `FragmentC_1`：目标 tensor为 `make_tensor<ElementAcc>(make_shape(get<0>(TileShape{}), get<0>(TileShape{})))`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1036 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1036)

<a id="args-dcae339e4e90c3"></a> `FragmentC_1`：目标 tensor为 `sDelta`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1058 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1058)

<a id="args-e134c896436151"></a> `FragmentC_1`：目标 tensor为 `sDeltaA_Col`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1057 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1057)

<a id="args-653bf78794ccbc"></a> `FragmentC_1`：目标 tensor为 `sDeltaA_Row`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1056 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1056)

<a id="args-3c2195ca2d42f4"></a> `FragmentC_1`：目标 tensor为 `tQ`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 1042 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L1042)

<a id="args-c952018d4ea8b1"></a> `FrgLayout`：目标 tensor为 `cD_epi`。 [epilogue_moe_finalize.hpp 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L317)

<a id="args-14f1edabeb2769"></a> `FrgLayout`：目标 tensor为 `gBias_epi`。 [epilogue_moe_finalize.hpp 第 300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L300)

<a id="args-3815a428cf3093"></a> `FrgLayout`：目标 tensor为 `gC_epi`。 [epilogue_moe_finalize.hpp 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L299)

<a id="args-446977b6009341"></a> `FrgLayout`：目标 tensor为 `gD_epi`。 [epilogue_moe_finalize.hpp 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L298)

<a id="args-a57a9bfba7433e"></a> `FrgLayout`：目标 tensor为 `gScale_epi`。 [epilogue_moe_finalize.hpp 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L302)

<a id="args-d11a7cd65033cc"></a> `FrgLayout`：目标 tensor为 `sD`。 [epilogue_moe_finalize.hpp 第 272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L272)

<a id="args-56fa84d44342bf"></a> `FrgTensorC`：目标 tensor为 `sS`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1114 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1114)

<a id="args-b9c7e798a0c3ea"></a> `FrgTensorC`：目标 tensor为 `sZ`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1125 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1125)

<a id="args-02e0c05fa55580"></a> `Fused_Moe_Kernel_routine_sm80`：目标 tensor为 `cOutput`。 [fused_moe_kernel_routine.cuh 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L437)

<a id="args-7fb03da2b61f8d"></a> `Fused_Moe_Kernel_routine_sm80`：目标 tensor为 `gO`。 [fused_moe_kernel_routine.cuh 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L433)

<a id="args-704dadb7c02e12"></a> `Fused_Moe_Kernel_routine_sm80`：目标 tensor为 `sInput`。 [fused_moe_kernel_routine.cuh 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L158)

<a id="args-ee21840f4a904c"></a> `Fused_Moe_Kernel_routine_sm80`：目标 tensor为 `sO`。 [fused_moe_kernel_routine.cuh 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L417)

<a id="args-ce14b7ff09c25c"></a> `Fused_Moe_Kernel_routine_sm80`：目标 tensor为 `sfc1_gate_weight`。 [fused_moe_kernel_routine.cuh 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L163)

<a id="args-d637d9440c4467"></a> `Fused_Moe_Kernel_routine_sm80`：目标 tensor为 `sfc1_weight`。 [fused_moe_kernel_routine.cuh 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L160)

<a id="args-1488a8cf518b26"></a> `FusionTensorMaps`：目标 tensor为 `gD_epi`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 775 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L775)

<a id="args-b20ae8f8367cd2"></a> `FusionTensorMaps`：目标 tensor为 `sC_epi`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L532)

<a id="args-97cfa4f7a92a0e"></a> `FusionTensorMaps`：目标 tensor为 `sD_epi`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 740 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L740)

<a id="args-fc01c53272a61f"></a> `GTensorA`：目标 tensor为 `fragment_compute`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1112)

<a id="args-f009e1060a3355"></a> `GTensorA`：目标 tensor为 `tensor_compute_ind_sw`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 1127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L1127)

<a id="args-1a1323f4fd355e"></a> `GTensorB`：目标 tensor为 `fragment_compute`。 [sm100_mma_warpspecialized_emulated.hpp 第 747 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L747)

<a id="args-f386a95f2d57b9"></a> `GTensorB`：目标 tensor为 `tensor_compute_ind_sw`。 [sm100_mma_warpspecialized_emulated.hpp 第 757 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L757)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
