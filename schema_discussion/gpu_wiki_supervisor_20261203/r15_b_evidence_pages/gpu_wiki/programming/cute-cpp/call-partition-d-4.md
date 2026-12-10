# partition_D · 调用时的参数与作用域（4）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7626c2c1fbb284"></a> `Params`：目标 tensor为 `gK`。 [mainloop_fwd_sm80.hpp 第 728 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L728)

<a id="args-766122e81031be"></a> `Params`：目标 tensor为 `gO`。 [sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L192)

<a id="args-431322cddd0403"></a> `Params`：目标 tensor为 `gV`。 [mainloop_fwd_sm80.hpp 第 732 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L732)

<a id="args-90224091f747d0"></a> `Params`：目标 tensor为 `gdK`。 [epilogue_bwd.hpp 第 208 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L208)

<a id="args-226b9aca1ab7c8"></a> `Params`：目标 tensor为 `gdKaccum`。 [epilogue_bwd.hpp 第 508 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L508)

<a id="args-e29e5c62fda031"></a> `Params`：目标 tensor为 `gdQ`。 [flash_bwd_postprocess_kernel.h 第 235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L235)

<a id="args-09dbd7150b531b"></a> `Params`：目标 tensor为 `gdQaccum`。 [mainloop_bwd_sm80.hpp 第 457 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L457)

<a id="args-182e1f2a1c0db0"></a> `Params`：目标 tensor为 `gdV`。 [epilogue_bwd.hpp 第 210 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L210)

<a id="args-0b86af79288887"></a> `Params`：目标 tensor为 `gdVaccum`。 [epilogue_bwd.hpp 第 477 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L477)

<a id="args-acbf110ee25af6"></a> `Params`：目标 tensor为 `gmem`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 974 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L974)

<a id="args-cb2a11a02614df"></a> `Params`：目标 tensor为 `preds`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 975 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L975)

<a id="args-52cfdb6b20739c"></a> `Params`：目标 tensor为 `recast<ElementE>(tCtE)`。 [sm100_sparse_mma_warpspecialized.hpp 第 736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L736)

<a id="args-4265f45870deb7"></a> `Params`：目标 tensor为 `sA`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L358)

<a id="args-2ca7267d94b816"></a> `Params`：目标 tensor为 `sAux`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L364)

<a id="args-5e6b4a9e4b0387"></a> `Params`：目标 tensor为 `sB`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L361)

<a id="args-3c8256e6538c8f"></a> `Params`：目标 tensor为 `sDQ`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1448 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1448)

<a id="args-e596fbae938fbe"></a> `Params`：目标 tensor为 `sDS`。 [mainloop.cuh 第 431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L431)

<a id="args-0931c7a467b62f"></a> `Params`：目标 tensor为 `sK`。 [sparse_mainloop.cuh 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L252)

<a id="args-0bf3bc93951590"></a> `Params`：目标 tensor为 `sKK_inv_curr`。 [mainloop_kda_fwd.hpp 第 2006 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L2006)

<a id="args-0cc796f11ad4ac"></a> `Params`：目标 tensor为 `sKK_inv_pipe_slice`。 [mainloop_kda_fwd.hpp 第 985 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L985)

<a id="args-97d82cd7414a00"></a> `Params`：目标 tensor为 `sKK_inv_r_c`。 [mainloop_kda_fwd.hpp 第 1654 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1654)

<a id="args-2f253bd7ad2b6c"></a> `Params`：目标 tensor为 `sKK_r_c`。 [mainloop_kda_fwd.hpp 第 1736 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1736)

<a id="args-6c549932984e38"></a> `Params`：目标 tensor为 `sK_scaled_cur`。 [mainloop_kda_fwd.hpp 第 1101 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1101)

<a id="args-6256fa5a8df23e"></a> `Params`：目标 tensor为 `sLSE`。 [mainloop_bwd_sm80.hpp 第 453 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L453)

<a id="args-4f03801cb28d23"></a> `Params`：目标 tensor为 `sO`。 [mainloop_kda_fwd.hpp 第 884 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L884)

<a id="args-17746521ac22c2"></a> `Params`：目标 tensor为 `sQ`。 [mainloop.cuh 第 413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L413)

<a id="args-0a8968d28cbc04"></a> `Params`：目标 tensor为 `sQK_curr`。 [mainloop_kda_fwd.hpp 第 2005 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L2005)

<a id="args-f423bde686f57c"></a> `Params`：目标 tensor为 `sQK_r_c`。 [mainloop_kda_fwd.hpp 第 1662 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1662)

<a id="args-7cf355c44363a4"></a> `Params`：目标 tensor为 `sQ_scaled_cur`。 [mainloop_kda_fwd.hpp 第 1083 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1083)

<a id="args-d3be6c46b61424"></a> `Params`：目标 tensor为 `sQv`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L683)

<a id="args-7636b6d04ccaf5"></a> `Params`：目标 tensor为 `sS`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1195)

<a id="args-1f838d64a53101"></a> `Params`：目标 tensor为 `sSFA`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L723)

<a id="args-2e4fdd4df25b95"></a> `Params`：目标 tensor为 `sSFB`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 727 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L727)

<a id="args-9f9896b0c46cc7"></a> `Params`：目标 tensor为 `sSFK`。 [mainloop.cuh 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L422)

<a id="args-0eed0a217aeb02"></a> `Params`：目标 tensor为 `sSFQ`。 [mainloop.cuh 第 416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L416)

<a id="args-2613c2cda9b2e5"></a> `Params`：目标 tensor为 `sSFVt`。 [mainloop.cuh 第 428 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L428)

<a id="args-ea1600732d1252"></a> `Params`：目标 tensor为 `sV`。 [sparse_mainloop.cuh 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L254)

<a id="args-7604d54e9a973c"></a> `Params`：目标 tensor为 `sVt`。 [mainloop.cuh 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L425)

<a id="args-b434a081279ede"></a> `Params`：目标 tensor为 `sZ`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1206)

<a id="args-a50ca4c419cd38"></a> `Params`：目标 tensor为 `sdKV`。 [epilogue_bwd.hpp 第 441 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L441)

<a id="args-3c8bdf6172f1d8"></a> `Params`：目标 tensor为 `sdO`。 [mainloop_bwd_sm80.hpp 第 451 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L451)

<a id="args-3b9379fba5bfa4"></a> `Params`：目标 tensor为 `sdPsum`。 [mainloop_bwd_sm80.hpp 第 455 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L455)

<a id="args-9016c1910efac2"></a> `Params`：目标 tensor为 `sdQ`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 760 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L760)

<a id="args-4994ca42ae2fab"></a> `Params`：目标 tensor为 `sdQaccum`。 [flash_bwd_postprocess_kernel.h 第 193 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L193)

<a id="args-3e1e338219def6"></a> `Params`：目标 tensor为 `select_tensor<1`，`0>(gKV)`。 [mainloop_kda_fwd.hpp 第 945 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L945)

<a id="args-323060e885193e"></a> `Params`：目标 tensor为 `tCtSFA_compact`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 787 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L787)

<a id="args-b527a6e6e97afb"></a> `Params`：目标 tensor为 `tCtSFB_compact`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 793 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L793)

<a id="args-86f3fc99f81d75"></a> `Params`：目标 tensor为 `tDVrP`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1238)

<a id="args-f9329a38df318e"></a> `Params`：目标 tensor为 `tOcO_i`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 830 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L830)

<a id="args-7810c69b5677dc"></a> `Params`：目标 tensor为 `tOcO_i(make_coord(_, _), _)`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 831 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L831)

<a id="args-6277658e5a8c4b"></a> `Params`：目标 tensor为 `tOgO_i`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 831 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L831)

<a id="args-dd503abf1ff59c"></a> `Params`：目标 tensor为 `tOsO_i(make_coord(_, _), _)`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 832 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L832)

<a id="args-61d35eb82ee142"></a> `Params`：目标 tensor为 `tOtO_i`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 926 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L926)

<a id="args-9a1392ae2a93c2"></a> `Params`：目标 tensor为 `tScS`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 557 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L557)

<a id="args-e89befdfca1d70"></a> `Params`：目标 tensor为 `tScS_v`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 1009 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L1009)

<a id="args-6fb023548e6cb7"></a> `Params`：目标 tensor为 `tStS_P`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 568 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L568)

<a id="args-f74b92be9e1b2c"></a> `Params`：目标 tensor为 `tStS_v`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L562)

<a id="args-9294054bf63455"></a> `ProblemShape`：目标 tensor为 `tOcO_i`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 857 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L857)

<a id="args-e3d69131072816"></a> `ProblemShape`：目标 tensor为 `tOcO_i(make_coord(_, _), _)`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 781 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L781)

<a id="args-ffb4691241e04f"></a> `ProblemShape`：目标 tensor为 `tOgO_i`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L773)

<a id="args-55c8d9b7d0575f"></a> `ProblemShape`：目标 tensor为 `tOsO_i(make_coord(_, _), _)`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 782 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L782)

<a id="args-7ea8322340b9f9"></a> `ProblemShape`：目标 tensor为 `tOtO_i`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 858 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L858)

<a id="args-095a4111a3aa6f"></a> `ProblemShape`：目标 tensor为 `tScS`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 526 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L526)

<a id="args-871fbd426a8910"></a> `ProblemShape`：目标 tensor为 `tScS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 936 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L936)

<a id="args-3ab424cc029b36"></a> `ProblemShape`：目标 tensor为 `tStS_P`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 537 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L537)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
