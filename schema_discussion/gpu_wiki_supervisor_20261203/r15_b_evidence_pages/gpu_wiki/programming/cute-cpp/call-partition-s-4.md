# partition_S · 调用时的参数与作用域（4）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7c2e7be3b741bf"></a> `KTileIterator`：源 tensor为 `gScaleA`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 424 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L424)

<a id="args-2f7d5e85ba1beb"></a> `KTileIterator`：源 tensor为 `gScaleB`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 428 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L428)

<a id="args-3c2de74557428f"></a> `KTileIterator`：源 tensor为 `identSFA_k_compact`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 937 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L937)

<a id="args-7db6943d67749f"></a> `KTileIterator`：源 tensor为 `identSFB_k_compact`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 942 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L942)

<a id="args-29c809690c8c15"></a> `LayoutOut`：源 tensor为 `gS`。 [mixed_input_utils.hpp 第 609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L609)

<a id="args-4a7fdd54eb13bf"></a> `LayoutOut`：源 tensor为 `gZ`。 [mixed_input_utils.hpp 第 620 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L620)

<a id="args-1014683c8bd521"></a> `MainloopParams`：源 tensor为 `gSFA_mkl`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 722 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L722)

<a id="args-1f03994f06f06c"></a> `MainloopParams`：源 tensor为 `gSFB_nkl`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 727 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L727)

<a id="args-4ca327ee3e2e45"></a> `MainloopParams`：源 tensor为 `identSFA_mkl`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 723 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L723)

<a id="args-f6efbb14bdf707"></a> `MainloopParams`：源 tensor为 `identSFB_nkl`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 728 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L728)

<a id="args-d78d67927a2682"></a> `MainloopStorage`：源 tensor为 `flat_divide(sX_epi, EpilogueTile{})`。 [sm100_ssd_epilogue.hpp 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L315)

<a id="args-13d559f6eddbe4"></a> `MainloopStorage`：源 tensor为 `sY_epi`。 [sm100_ssd_epilogue.hpp 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L329)

<a id="args-e8d1af75d8329c"></a> `MainloopStorage`：源 tensor为 `tInter_epi`。 [sm100_ssd_epilogue.hpp 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L288)

<a id="args-a3ecc5eda6b595"></a> `MainloopStorage`：源 tensor为 `tIntra_epi`。 [sm100_ssd_epilogue.hpp 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L287)

<a id="args-cfc2c750b86176"></a> `NoOpRefill`：源 tensor为 `as_position_independent_swizzle_tensor(sK)`。 [mainloop.cuh 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L566)

<a id="args-d92f4515cd846a"></a> `NoOpRefill`：源 tensor为 `as_position_independent_swizzle_tensor(sQ)`。 [mainloop.cuh 第 561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L561)

<a id="args-7c0c610f1d3201"></a> `NoOpRefill`：源 tensor为 `as_position_independent_swizzle_tensor(sSFK)`。 [mainloop.cuh 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L589)

<a id="args-d288ab689f1973"></a> `NoOpRefill`：源 tensor为 `as_position_independent_swizzle_tensor(sSFQ_full)`。 [mainloop.cuh 第 582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L582)

<a id="args-2ceef77eb345ca"></a> `NoOpRefill`：源 tensor为 `as_position_independent_swizzle_tensor(sSFVt)`。 [mainloop.cuh 第 596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L596)

<a id="args-5ac67556c67d3c"></a> `NoOpRefill`：源 tensor为 `as_position_independent_swizzle_tensor(sVt)`。 [mainloop.cuh 第 571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L571)

<a id="args-12222c8500b3fc"></a> `OutputWriter`：源 tensor为 `sO`。 [output_writer.cuh 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L93)

<a id="args-24b472eef5ceed"></a> `PackGQAManager`：源 tensor为 `cQ`。 [pack_gqa.h 第 89 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L89)

<a id="args-35968874eee6dd"></a> `PagedKVManager`：源 tensor为 `cK`。 [paged_kv.h 第 122 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L122)

<a id="args-9a011486caa1dc"></a> `PagedKVManager`：源 tensor为 `cV`。 [paged_kv.h 第 127 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L127)

<a id="args-80e4d63f10b4c3"></a> `Params`：源 tensor为 `cDQ`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1454 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1454)

<a id="args-600cd81a49ccf6"></a> `Params`：源 tensor为 `cKV`。 [mainloop_fwd_sm80.hpp 第 382 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L382)

<a id="args-524d46784220d7"></a> `Params`：源 tensor为 `cLSE`。 [mainloop_bwd_sm80.hpp 第 537 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L537)

<a id="args-22f7a0633ab873"></a> `Params`：源 tensor为 `cQ`。 [mainloop_fwd_sm80.hpp 第 403 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L403)

<a id="args-4c4f6ea56cec06"></a> `Params`：源 tensor为 `cute::as_position_independent_swizzle_tensor(sQ)`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1134 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1134)

<a id="args-f9fb0d0c266369"></a> `Params`：源 tensor为 `cute::as_position_independent_swizzle_tensor(sV)`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 830 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L830)

<a id="args-a1aecb9f656785"></a> `Params`：源 tensor为 `flat_divide(sVt, LDSM_divide_shape{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 708 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L708)

<a id="args-220b66e5d1cfc4"></a> `Params`：源 tensor为 `gA`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L357)

<a id="args-4f0a108093cdca"></a> `Params`：源 tensor为 `gAux`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L363)

<a id="args-9a343d632acb40"></a> `Params`：源 tensor为 `gB`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L360)

<a id="args-a481193c81a452"></a> `Params`：源 tensor为 `gD0_red`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L342)

<a id="args-5a89ec09267bce"></a> `Params`：源 tensor为 `gDS`。 [mainloop.cuh 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L430)

<a id="args-e0cd2a2ba0634c"></a> `Params`：源 tensor为 `gD_mc_red`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L262)

<a id="args-36d982468d5821"></a> `Params`：源 tensor为 `gK`。 [mainloop.cuh 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L418)

<a id="args-cf124871e79aac"></a> `Params`：源 tensor为 `gK_TMA`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 671 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L671)

<a id="args-b70c09b8425a33"></a> `Params`：源 tensor为 `gK_tiled`。 [sparse_mainloop.cuh 第 251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L251)

<a id="args-b0a0eb192bda63"></a> `Params`：源 tensor为 `gKnew`。 [mainloop_fwd_sm80.hpp 第 725 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L725)

<a id="args-39937fb41de03e"></a> `Params`：源 tensor为 `gKnew_TMA`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1491 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1491)

<a id="args-5f561249f6babc"></a> `Params`：源 tensor为 `gLSE`。 [mainloop_bwd_sm80.hpp 第 452 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L452)

<a id="args-c5ab480c420061"></a> `Params`：源 tensor为 `gO`。 [flash_bwd_preprocess_kernel.h 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L172)

<a id="args-35ce458f9b69f9"></a> `Params`：源 tensor为 `gQ`。 [mainloop.cuh 第 412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L412)

<a id="args-a8062237367b8e"></a> `Params`：源 tensor为 `gQv`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 682 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L682)

<a id="args-7f861918024500"></a> `Params`：源 tensor为 `gS`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1194)

<a id="args-7c17bb147dd97c"></a> `Params`：源 tensor为 `gSFA_mkl`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L720)

<a id="args-4b51f70fd8e7a4"></a> `Params`：源 tensor为 `gSFB_nkl`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 725 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L725)

<a id="args-e8f518324b0c86"></a> `Params`：源 tensor为 `gSFK`。 [mainloop.cuh 第 421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L421)

<a id="args-b9357cf608cda9"></a> `Params`：源 tensor为 `gSFQ`。 [mainloop.cuh 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L415)

<a id="args-e871bdb1cff402"></a> `Params`：源 tensor为 `gSFVt`。 [mainloop.cuh 第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L427)

<a id="args-5737e43fa1d713"></a> `Params`：源 tensor为 `gV`。 [mainloop_fwd_sm80.hpp 第 360 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L360)

<a id="args-4d8eb19056b028"></a> `Params`：源 tensor为 `gV_tiled`。 [sparse_mainloop.cuh 第 253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L253)

<a id="args-4ca2d2f06bf91a"></a> `Params`：源 tensor为 `gVnew`。 [mainloop_fwd_sm80.hpp 第 729 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L729)

<a id="args-7952de2f06e90d"></a> `Params`：源 tensor为 `gVnewt_TMA`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1494 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1494)

<a id="args-7b8c15f2fd955c"></a> `Params`：源 tensor为 `gVt`。 [mainloop.cuh 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L424)

<a id="args-9446e6dba15dbe"></a> `Params`：源 tensor为 `gVt_TMA`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 674 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L674)

<a id="args-0d5a2c7db9e919"></a> `Params`：源 tensor为 `gZ`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1205)

<a id="args-9f7eccad2c2afc"></a> `Params`：源 tensor为 `gdO`。 [mainloop_bwd_sm80.hpp 第 450 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L450)

<a id="args-1ed3bac81d0ada"></a> `Params`：源 tensor为 `gdPsum`。 [mainloop_bwd_sm80.hpp 第 454 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L454)

<a id="args-c632c3de139269"></a> `Params`：源 tensor为 `gdQaccum`。 [flash_bwd_postprocess_kernel.h 第 192 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L192)

<a id="args-bfc77a7ae139ba"></a> `Params`：源 tensor为 `identSFA_mkl`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 721 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L721)

<a id="args-6b8b074a5d2c28"></a> `Params`：源 tensor为 `identSFB_nkl`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 726 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L726)

<a id="args-5c7d30cbe7cb68"></a> `Params`：源 tensor为 `make_tensor<ElementPartial>(TileShape_MK{})`。 [flash_fwd_combine_kernel.h 第 422 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L422)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
