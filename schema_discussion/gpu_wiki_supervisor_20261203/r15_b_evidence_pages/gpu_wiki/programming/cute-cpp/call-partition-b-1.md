# partition_B · 调用时的参数与作用域（1）

按所选 MMA 的 B 操作数映射取当前线程分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-94d5a89fc9f1e1"></a> B tensor为 `gABPre`。 [hgemv_cute.cu 第 240 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L240)

<a id="args-17511483977ada"></a> B tensor为 `gB`。 [hgemv_cute.cu 第 237 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L237)

<a id="args-77039fbc5b8c54"></a> B tensor为 `sA`。 [group_gemm_fp8.cu 第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L132)

<a id="args-2176f0e9b29d61"></a> B tensor为 `sX`。 [gemm_bf16xfp32.cu 第 237 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L237)

<a id="args-304437aa6eb1d9"></a> `ALoadTransformOp`：B tensor为 `cB`。 [cooperative_gemm.hpp 第 203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L203)

<a id="args-88b465ad639594"></a> `ALoadTransformOp`：B tensor为 `rounded_sB`。 [gemm.hpp 第 580 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L580)

<a id="args-171696f655a64e"></a> `ALoadTransformOp`：B tensor为 `sB`。 [cooperative_gemm.hpp 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L188)

<a id="args-af6bc5ab1345f0"></a> `Alpha`：B tensor为 `gB`。 [01_mma_sm100.cu 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L206)

<a id="args-62eb393b58f23c"></a> `Alpha`：B tensor为 `sB`。 [sgemm_2.cu 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L141)

<a id="args-6f2f25fe99063d"></a> `DstTensor`：B tensor为 `cK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L204)

<a id="args-f4b6f8cdd13d2e"></a> `DstTensor`：B tensor为 `cV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L233)

<a id="args-62bff2d2feacd3"></a> `DstTensor`：B tensor为 `gK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L203)

<a id="args-ec704886187a95"></a> `DstTensor`：B tensor为 `gV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L232)

<a id="args-e27f0037044981"></a> `DstTensor`：B tensor为 `make_tensor( (Element*)nullptr, make_ordered_layout(select<1, 2>(TileShapeQK{}), Step<_1, _0>{}))`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L206)

<a id="args-3cb41b99a93f8b"></a> `DstTensor`：B tensor为 `make_tensor((Element*)nullptr, make_layout(select<1, 2>(TileShapePV{})))`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L234)

<a id="args-acd32f25bef20e"></a> `FrgTensorC`：B tensor为 `gmma_sB`。 [sm90_mma_multistage_gmma_rs_warpspecialized.hpp 第 466 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L466)

<a id="args-f0b37a2f28177d"></a> `FrgTensorC`：B tensor为 `gmma_sB_position_dependent`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L555)

<a id="args-faf19337cd3168"></a> `FrgTensorC`：B tensor为 `sB`。 [sm90_mma_tma_gmma_ss_warpspecialized.hpp 第 457 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L457)

<a id="args-474004df3efc31"></a> `Gather`：B tensor为 `gCL`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1029 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1029)

<a id="args-192956305b33fc"></a> `Gather`：B tensor为 `gCLT`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1031 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1031)

<a id="args-e01f23fa122322"></a> `Gather`：B tensor为 `gKR`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1030 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1030)

<a id="args-9de78a4fca3f23"></a> `KTileIterator`：B tensor为 `gB_nk`。 [sm100_implicit_gemm_umma_warpspecialized.hpp 第 792 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L792)

<a id="args-ff5586b30b65ce"></a> `KTileIterator`：B tensor为 `gB_nkl`。 [sm100_mma_warpspecialized_emulated.hpp 第 545 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L545)

<a id="args-003c46c906b421"></a> `KTileIterator`：B tensor为 `sB`。 [sm90_mma_tma_gmma_ss.hpp 第 419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L419)

<a id="args-56954be388fffe"></a> `MainloopParams`：B tensor为 `gB_nkl`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L663)

<a id="args-53100c8208cafc"></a> `Params`：B tensor为 `gB_imag_nkl`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 568 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L568)

<a id="args-35ffb2ece64850"></a> `Params`：B tensor为 `gB_nkl`。 [sm100_mma_warpspecialized.hpp 第 519 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L519)

<a id="args-36615b5a72a7c0"></a> `Params`：B tensor为 `gB_real_nkl`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 567 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L567)

<a id="args-34eadde242e73e"></a> `Params`：B tensor为 `gDO`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 482 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L482)

<a id="args-72a9f862bf2953"></a> `Params`：B tensor为 `gK`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L480)

<a id="args-840e0e722c16c9"></a> `Params`：B tensor为 `gK_kdl`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L209)

<a id="args-022c63fe33f39e"></a> `Params`：B tensor为 `gQ`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L480)

<a id="args-1a64e10a9d556b"></a> `Params`：B tensor为 `gSFB_nkl`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 757 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L757)

<a id="args-d4ade704245381"></a> `Params`：B tensor为 `gV`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 482 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L482)

<a id="args-43cb8189cb77db"></a> `Params`：B tensor为 `gV_dkl`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L224)

<a id="args-3e194828b97699"></a> `Params`：B tensor为 `sAux`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L477)

<a id="args-c40d5090bde08d"></a> `Params`：B tensor为 `sB`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L467)

<a id="args-2e01d6f1d627b4"></a> `Params`：B tensor为 `sDO`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L618)

<a id="args-4e857b64898a78"></a> `Params`：B tensor为 `sDOp`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L625)

<a id="args-cf14a84e383740"></a> `Params`：B tensor为 `sK`。 [fmha_collective_tma.hpp 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L287)

<a id="args-9aa98bc8f51a7a"></a> `Params`：B tensor为 `sKK_opd`。 [mainloop_kda_fwd.hpp 第 842 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L842)

<a id="args-937f4829066aed"></a> `Params`：B tensor为 `sKp`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 643 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L643)

<a id="args-40170755996bbb"></a> `Params`：B tensor为 `sKqk`。 [mainloop_kda_fwd.hpp 第 819 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L819)

<a id="args-60c44e13ffaf28"></a> `Params`：B tensor为 `sQ`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L610)

<a id="args-b3fe6d85317578"></a> `Params`：B tensor为 `sQK`。 [mainloop_kda_fwd.hpp 第 878 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L878)

<a id="args-5b77f1d69cd484"></a> `Params`：B tensor为 `sQ_K_scaled`。 [mainloop_kda_fwd.hpp 第 834 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L834)

<a id="args-b7f468fdb02470"></a> `Params`：B tensor为 `sQ_K_scaled_Kt`。 [mainloop_kda_fwd.hpp 第 1266 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1266)

<a id="args-9e01359a269082"></a> `Params`：B tensor为 `sQp`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 630 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L630)

<a id="args-9adf4e534145fa"></a> `Params`：B tensor为 `sV`。 [fmha_collective_tma.hpp 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L298)

<a id="args-9de6db031a036d"></a> `ResidueMNK`：B tensor为 `sB`。 [sm70_mma_twostage.hpp 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L508)

<a id="args-84e3a20aa5f7e9"></a> `SharedStorage`：B tensor为 `gB`。 [tgv_gemm.cuh 第 345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L345)

<a id="args-c039daf0858aaa"></a> `SrcTensor`：B tensor为 `cK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L226)

<a id="args-2f760eb3b0ae22"></a> `SrcTensor`：B tensor为 `cV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L252)

<a id="args-0ad9c5b693cb4a"></a> `SrcTensor`：B tensor为 `gK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L225)

<a id="args-bd1e1297ee7854"></a> `SrcTensor`：B tensor为 `gV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L251)

<a id="args-3e337940c5198e"></a> `SrcTensor`：B tensor为 `make_tensor((Element*) nullptr, make_layout(select<1,2>(TileShapePV{})))`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L253)

<a id="args-b89eceb6d7a145"></a> `SrcTensor`：B tensor为 `make_tensor((Element*) nullptr, make_ordered_layout(select<1,2>(TileShapeQK{}), Step<_1, _0>{}))`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L228)

<a id="args-65782b2e5b3701"></a> `TensorMaps`：B tensor为 `gB_nkl`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 759 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L759)

<a id="args-e3b3d049aa3d62"></a> `TensorMaps`：B tensor为 `gSFB_nkl`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 766 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L766)

<a id="args-df0dda7b6e03be"></a> `TensorStorage`：B tensor为 `gB_mkl`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L492)

<a id="args-79e67291d67b81"></a> `TensorStorage`：B tensor为 `gX_mkl`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 372 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L372)

<a id="args-0226b973d1a71d"></a> `TensorStorage`：B tensor为 `sB`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 620 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L620)

<a id="args-ccfd3ed951e177"></a> `TensorStorage`：B tensor为 `sP`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 1068 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L1068)

<a id="args-fe92efb57d6497"></a> `TensorStorage`：B tensor为 `sX`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 755 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L755)

<a id="args-b93b020559dee0"></a> `ThrMMA`：B tensor为 `BTensor&& btensor`。 [mma_atom.hpp 第 489 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L489)

[返回partition_B 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
