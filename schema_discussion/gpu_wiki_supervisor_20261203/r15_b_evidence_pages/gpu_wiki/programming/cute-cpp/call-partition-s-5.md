# partition_S · 调用时的参数与作用域（5）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-caff75f0de557a"></a> `Params`：源 tensor为 `pD_red`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L260)

<a id="args-6ad8be9186e5a7"></a> `Params`：源 tensor为 `quantized_regs`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 973 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L973)

<a id="args-c60fa951584a72"></a> `Params`：源 tensor为 `recast<ElementE>(sE)`。 [sm100_sparse_mma_warpspecialized.hpp 第 733 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L733)

<a id="args-8d58a6573e830f"></a> `Params`：源 tensor为 `s`。 [store_tma.hpp 第 210 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L210)

<a id="args-c8a0194832c249"></a> `Params`：源 tensor为 `sA_LDSM`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 977 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L977)

<a id="args-7d346351f049e2"></a> `Params`：源 tensor为 `sAqkq_c_j`。 [mainloop_kda_fwd.hpp 第 1619 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1619)

<a id="args-bd83410c6ea361"></a> `Params`：源 tensor为 `sAqkq_r_j`。 [mainloop_kda_fwd.hpp 第 1549 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1549)

<a id="args-01e148c58da0c5"></a> `Params`：源 tensor为 `sDQ`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L531)

<a id="args-27eae0cbcad917"></a> `Params`：源 tensor为 `sK`。 [mainloop_fwd_sm80.hpp 第 377 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L377)

<a id="args-55a52a9f8e9583"></a> `Params`：源 tensor为 `sKK_inv_curr`。 [mainloop_kda_fwd.hpp 第 1981 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1981)

<a id="args-12fa9a383d4fec"></a> `Params`：源 tensor为 `sKK_inv_pipe_slice`。 [mainloop_kda_fwd.hpp 第 1001 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1001)

<a id="args-aab0e60ad40bb8"></a> `Params`：源 tensor为 `sKqk_c_j`。 [mainloop_kda_fwd.hpp 第 1631 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1631)

<a id="args-5a8065d816149e"></a> `Params`：源 tensor为 `sKqk_cur`。 [mainloop_kda_fwd.hpp 第 1089 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1089)

<a id="args-85668d65f101d9"></a> `Params`：源 tensor为 `sKqk_r_j`。 [mainloop_kda_fwd.hpp 第 1597 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1597)

<a id="args-a2e2241cdf1e0d"></a> `Params`：源 tensor为 `sKt`。 [mainloop_bwd_sm80.hpp 第 513 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L513)

<a id="args-b13a3a25ad2f60"></a> `Params`：源 tensor为 `sLSE`。 [flash_fwd_combine_kernel.h 第 341 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L341)

<a id="args-52d3aec2a49d53"></a> `Params`：源 tensor为 `sO`。 [sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L191)

<a id="args-d1da95339bf0a2"></a> `Params`：源 tensor为 `sPt`。 [mainloop_bwd_sm80.hpp 第 495 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L495)

<a id="args-b9113b1076a1e2"></a> `Params`：源 tensor为 `sQ`。 [mainloop_fwd_sm80.hpp 第 376 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L376)

<a id="args-e94489198e99a7"></a> `Params`：源 tensor为 `sQK_curr`。 [mainloop_kda_fwd.hpp 第 1980 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1980)

<a id="args-3e1deeaf0cc881"></a> `Params`：源 tensor为 `sQqk_cur`。 [mainloop_kda_fwd.hpp 第 1071 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1071)

<a id="args-742484b5868194"></a> `Params`：源 tensor为 `sQqk_r_j`。 [mainloop_kda_fwd.hpp 第 1582 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1582)

<a id="args-feee7cbed9db32"></a> `Params`：源 tensor为 `sQt`。 [mainloop_bwd_sm80.hpp 第 501 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L501)

<a id="args-b07cd83ba0da44"></a> `Params`：源 tensor为 `sV`。 [mainloop_bwd_sm80.hpp 第 484 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L484)

<a id="args-7461cdfe204ad8"></a> `Params`：源 tensor为 `sVkv`。 [mainloop_kda_fwd.hpp 第 897 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L897)

<a id="args-b0c5e2a1fd98f4"></a> `Params`：源 tensor为 `sVt`。 [mainloop_fwd_sm80.hpp 第 378 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L378)

<a id="args-e525fe19544209"></a> `Params`：源 tensor为 `sdK`。 [epilogue_bwd.hpp 第 209 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L209)

<a id="args-d6404ec2991fac"></a> `Params`：源 tensor为 `sdO`。 [mainloop_bwd_sm80.hpp 第 479 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L479)

<a id="args-88a380024decfb"></a> `Params`：源 tensor为 `sdOt`。 [mainloop_bwd_sm80.hpp 第 500 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L500)

<a id="args-b8ec072acdca2b"></a> `Params`：源 tensor为 `sdQ`。 [flash_bwd_postprocess_kernel.h 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L234)

<a id="args-8568c9918ad221"></a> `Params`：源 tensor为 `sdQaccum`。 [flash_bwd_postprocess_kernel.h 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L203)

<a id="args-201c4a437750a6"></a> `Params`：源 tensor为 `sdS`。 [mainloop_bwd_sm80.hpp 第 507 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L507)

<a id="args-bc48ce299691c3"></a> `Params`：源 tensor为 `sdSt`。 [mainloop_bwd_sm80.hpp 第 496 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L496)

<a id="args-2d34234e7b0d96"></a> `Params`：源 tensor为 `sdV`。 [epilogue_bwd.hpp 第 211 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L211)

<a id="args-f31e8dd5a5e8cd"></a> `Params`：源 tensor为 `select_tensor<1`，`0>(gKV)`。 [mainloop_kda_fwd.hpp 第 915 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L915)

<a id="args-2507fd52a85ffb"></a> `Params`：源 tensor为 `tCsSFA_compact`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 784 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L784)

<a id="args-5da65cac673ba1"></a> `Params`：源 tensor为 `tCsSFB_compact`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 790 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L790)

<a id="args-8a736263f9e58b"></a> `Params`：源 tensor为 `tDKtDK`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1074 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1074)

<a id="args-2387ff4e6cd951"></a> `Params`：源 tensor为 `tDPTtDPT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1224)

<a id="args-a4b11261276c9f"></a> `Params`：源 tensor为 `tDQtDQ`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1449)

<a id="args-bd354b1a4a0ff4"></a> `Params`：源 tensor为 `tDVcST`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1239)

<a id="args-e2c7b90445c918"></a> `Params`：源 tensor为 `tDVtDV`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1095 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1095)

<a id="args-13866fb9f194b0"></a> `Params`：源 tensor为 `tOcO_i`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 927 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L927)

<a id="args-64d8bd91d59f6d"></a> `Params`：源 tensor为 `tOtO0`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 828 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L828)

<a id="args-c39408fb26036d"></a> `Params`：源 tensor为 `tOtO1`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L829)

<a id="args-484f8b947d6906"></a> `Params`：源 tensor为 `tOtO_i`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 924 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L924)

<a id="args-638af2d80dc919"></a> `Params`：源 tensor为 `tOtO_i(make_coord(_, _), _)`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 830 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L830)

<a id="args-809483b70b594f"></a> `Params`：源 tensor为 `tSTtST`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1219)

<a id="args-3e097c597dd137"></a> `Params`：源 tensor为 `tScS_P`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 570 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L570)

<a id="args-218edb654f70c3"></a> `Params`：源 tensor为 `tScS_v`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 563 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L563)

<a id="args-df5e33700a0a78"></a> `Params`：源 tensor为 `tStS`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L556)

<a id="args-d35e6a214ade7d"></a> `Params`：源 tensor为 `tStS_v`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 1008 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L1008)

<a id="args-c5232316c396a2"></a> `ProblemShape`：源 tensor为 `tOcO_i`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 859 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L859)

<a id="args-0fee965f4a49b2"></a> `ProblemShape`：源 tensor为 `tOtO0`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L770)

<a id="args-5676b655fdc06f"></a> `ProblemShape`：源 tensor为 `tOtO1`。 [sm100_fmha_gen_mainloop_warpspecialized.hpp 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L771)

<a id="args-3e06ebce83e52e"></a> `ProblemShape`：源 tensor为 `tOtO_i`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 856 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L856)

<a id="args-d321a25a9d6baf"></a> `ProblemShape`：源 tensor为 `tOtO_i(make_coord(_, _), _)`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 780 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L780)

<a id="args-25a834b9063d68"></a> `ProblemShape`：源 tensor为 `tScS_P`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 539 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L539)

<a id="args-7900d2246d4f8f"></a> `ProblemShape`：源 tensor为 `tScS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 532 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L532)

<a id="args-565274d82c091e"></a> `ProblemShape`：源 tensor为 `tStS`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 525 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L525)

<a id="args-8d107c3e9ade12"></a> `ProblemShape`：源 tensor为 `tStS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 935 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L935)

<a id="args-fef04b50168bb7"></a> `ProblemShape_MNKL`：源 tensor为 `as_position_independent_swizzle_tensor(sA)`。 [sm120_sparse_mma_tma.hpp 第 762 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L762)

<a id="args-6ce9ace67e6502"></a> `ProblemShape_MNKL`：源 tensor为 `as_position_independent_swizzle_tensor(sB)`。 [sm120_sparse_mma_tma.hpp 第 768 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L768)

<a id="args-34af776ffa89cc"></a> `ProblemShape_MNKL`：源 tensor为 `as_position_independent_swizzle_tensor(sE)`。 [sm120_sparse_mma_tma.hpp 第 777 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L777)

<a id="args-3ef3eac1fc879f"></a> `ProblemShape_MNKL`：源 tensor为 `as_position_independent_swizzle_tensor(sSFA)`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 1070 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1070)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
