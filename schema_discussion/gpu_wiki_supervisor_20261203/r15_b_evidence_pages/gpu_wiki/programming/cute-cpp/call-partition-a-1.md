# partition_A · 调用时的参数与作用域（1）

按所选 MMA 的 A 操作数映射取当前线程分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-42871f4cd08903"></a> A tensor为 `gA`。 [hgemv_cute.cu 第 236 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L236)

<a id="args-7c288beda5b3f5"></a> A tensor为 `gABPre`。 [hgemv_cute.cu 第 239 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L239)

<a id="args-2b986ceb245dce"></a> A tensor为 `sB`。 [group_gemm_fp8.cu 第 131 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L131)

<a id="args-e0d8fd36b02ef7"></a> A tensor为 `sW`。 [gemm_bf16xfp32.cu 第 236 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L236)

<a id="args-52509aa46fc9fb"></a> `ALoadTransformOp`：A tensor为 `cA`。 [cooperative_gemm.hpp 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L202)

<a id="args-d0709bab5d8eda"></a> `ALoadTransformOp`：A tensor为 `rounded_sA`。 [gemm.hpp 第 579 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L579)

<a id="args-2f3bb627489088"></a> `ALoadTransformOp`：A tensor为 `sA`。 [cooperative_gemm.hpp 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L187)

<a id="args-4942be4a1566b4"></a> `Alpha`：A tensor为 `gA`。 [01_mma_sm100.cu 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L205)

<a id="args-3c4ad7ddab79ea"></a> `Alpha`：A tensor为 `sA`。 [sgemm_2.cu 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L140)

<a id="args-25942bf8344f64"></a> `DstTensor`：A tensor为 `cQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L144)

<a id="args-f351fc094c6a9d"></a> `DstTensor`：A tensor为 `gQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L143)

<a id="args-2ee3cb590ff338"></a> `FrgTensorC`：A tensor为 `sA`。 [sm90_mma_tma_gmma_ss_warpspecialized.hpp 第 456 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L456)

<a id="args-b1d02f303bf946"></a> `FrgTensorC`：A tensor为 `sS`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1150 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1150)

<a id="args-acba695b67ecf9"></a> `FrgTensorC`：A tensor为 `sZ`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1158 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1158)

<a id="args-4b7b11ade437d5"></a> `Gather`：A tensor为 `cS`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1731 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1731)

<a id="args-d465999e8d71ec"></a> `Gather`：A tensor为 `gQL`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 935 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L935)

<a id="args-c7713a4fdad37d"></a> `Gather`：A tensor为 `gQR`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 936 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L936)

<a id="args-3f8576b614c777"></a> `KTileIterator`：A tensor为 `gA_mk`。 [sm100_implicit_gemm_umma_warpspecialized.hpp 第 791 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L791)

<a id="args-cf598b36885557"></a> `KTileIterator`：A tensor为 `gA_mkl`。 [sm100_mma_warpspecialized_emulated.hpp 第 544 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L544)

<a id="args-cc0a48c0debc26"></a> `KTileIterator`：A tensor为 `gS_mkl`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 937 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L937)

<a id="args-1d7b32e03c4a3b"></a> `KTileIterator`：A tensor为 `gZ_mkl`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 956 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L956)

<a id="args-e335175883fce3"></a> `KTileIterator`：A tensor为 `sA`。 [sm90_mma_tma_gmma_ss.hpp 第 418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L418)

<a id="args-0dc2ff8433e119"></a> `KTileIterator`：A tensor为 `sS`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 935 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L935)

<a id="args-53baf9cff1d8d6"></a> `KTileIterator`：A tensor为 `sZ`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 956 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L956)

<a id="args-7eed93cd419165"></a> `LayoutOut`：A tensor为 `sS`。 [mixed_input_utils.hpp 第 643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L643)

<a id="args-35c44c20bb3dc5"></a> `LayoutOut`：A tensor为 `sZ`。 [mixed_input_utils.hpp 第 660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L660)

<a id="args-78116680eb4938"></a> `MainloopParams`：A tensor为 `gA_mkl`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L662)

<a id="args-cb845872a8ec85"></a> `Params`：A tensor为 `cMq`。 [mainloop_kda_fwd.hpp 第 1449 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1449)

<a id="args-2311d1a9e90752"></a> `Params`：A tensor为 `cMq_quar`。 [mainloop_kda_fwd.hpp 第 813 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L813)

<a id="args-46727b28cbf028"></a> `Params`：A tensor为 `cST`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1232)

<a id="args-46d760637cce05"></a> `Params`：A tensor为 `cV`。 [mainloop_kda_fwd.hpp 第 857 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L857)

<a id="args-08e69bb9b20960"></a> `Params`：A tensor为 `gA_imag_mkl`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L565)

<a id="args-bdb8fdb222263b"></a> `Params`：A tensor为 `gA_mkl`。 [sm100_mma_warpspecialized.hpp 第 518 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L518)

<a id="args-d92976178078e0"></a> `Params`：A tensor为 `gA_real_mkl`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 564 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L564)

<a id="args-7d5479a5ff7889"></a> `Params`：A tensor为 `gDO`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L483)

<a id="args-3684a31c85a477"></a> `Params`：A tensor为 `gE_mkl`。 [sm100_sparse_mma_warpspecialized.hpp 第 669 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L669)

<a id="args-59ea04756d46c1"></a> `Params`：A tensor为 `gK`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 479 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L479)

<a id="args-1f4d0ac82723d5"></a> `Params`：A tensor为 `gQ`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L481)

<a id="args-8de3db81aed24b"></a> `Params`：A tensor为 `gQ_qdl`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L185)

<a id="args-9b2ba9c9ea9766"></a> `Params`：A tensor为 `gSFA_mkl`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 756 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L756)

<a id="args-31b0dbc61a600e"></a> `Params`：A tensor为 `gV`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L481)

<a id="args-047de4d3dad6d3"></a> `Params`：A tensor为 `sA`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 466 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L466)

<a id="args-969db40964fb4c"></a> `Params`：A tensor为 `sA_cur`。 [mainloop_kda_fwd.hpp 第 1064 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1064)

<a id="args-7112a8ceb548e9"></a> `Params`：A tensor为 `sAux`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 475 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L475)

<a id="args-e075b123a6edd5"></a> `Params`：A tensor为 `sDS`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L639)

<a id="args-c8fdda48f92cca"></a> `Params`：A tensor为 `sDSp`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 664 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L664)

<a id="args-b3e7e37f43e4ba"></a> `Params`：A tensor为 `sK`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L609)

<a id="args-3020409db4030f"></a> `Params`：A tensor为 `sQ`。 [fmha_collective_tma.hpp 第 286 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L286)

<a id="args-952c21db1af70d"></a> `Params`：A tensor为 `sS`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1240)

<a id="args-d8d6a35a8e5153"></a> `Params`：A tensor为 `sV`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 617 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L617)

<a id="args-a5394c351cea3b"></a> `Params`：A tensor为 `sZ`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1251)

<a id="args-1d3daa2bc0ff1f"></a> `ResidueMNK`：A tensor为 `sA`。 [sm70_mma_twostage.hpp 第 507 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L507)

<a id="args-f3c4d3465c96ba"></a> `SharedStorage`：A tensor为 `gA`。 [tgv_gemm.cuh 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L236)

<a id="args-20b2713fd158be"></a> `SrcTensor`：A tensor为 `cQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L171)

<a id="args-31daf98f073e5b"></a> `SrcTensor`：A tensor为 `gQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L170)

<a id="args-1291c3e5590824"></a> `TensorMaps`：A tensor为 `gA_mkl`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 758 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L758)

<a id="args-5372bbea3f235f"></a> `TensorMaps`：A tensor为 `gSFA_mkl`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 765 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L765)

<a id="args-bc199c0d6f5bb1"></a> `TensorStorage`：A tensor为 `gC_mkl`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L491)

<a id="args-8e0b1c5c417306"></a> `TensorStorage`：A tensor为 `sC`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 619 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L619)

<a id="args-95610595bb581f"></a> `TensorStorage`：A tensor为 `sDelta`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 843 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L843)

<a id="args-e19721463318ab"></a> `TensorStorage`：A tensor为 `sDeltaA`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 844 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L844)

<a id="args-22c48c211f33da"></a> `TensorStorage`：A tensor为 `sS`。 [mixed_input_utils.hpp 第 1158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1158)

<a id="args-b27cfd17f918fd"></a> `TensorStorage`：A tensor为 `sZ`。 [mixed_input_utils.hpp 第 1176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1176)

<a id="args-ef57310caf2b4a"></a> `ThrMMA`：A tensor为 `ATensor&& atensor`。 [mma_atom.hpp 第 478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L478)

<a id="args-559d1762791bfd"></a> `ThrMMA`：A tensor为 `atensor`。 [mma_atom.hpp 第 510 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L510)

[返回partition_A 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
