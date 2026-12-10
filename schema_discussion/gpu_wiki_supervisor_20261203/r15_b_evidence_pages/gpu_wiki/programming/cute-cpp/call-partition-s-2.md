# partition_S · 调用时的参数与作用域（2）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f6d477aa8f8ab4"></a> `AccLayout`：源 tensor为 `sD_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 644 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L644)

<a id="args-dc59d82dd92316"></a> `AccLayout`：源 tensor为 `tAcc_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L634)

<a id="args-c17b11b95ac23a"></a> `AccLayout`：源 tensor为 `tAcc_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 603 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L603)

<a id="args-8e5b88fb7a9e80"></a> `AccLayout`：源 tensor为 `tAcc_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 601 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L601)

<a id="args-8d612dd4bc942c"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `cA`。 [sm89_fp8_gemm_1d1d.cuh 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L230)

<a id="args-cebbd0699fa19d"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `cB`。 [sm89_fp8_gemm_1d1d.cuh 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L233)

<a id="args-aedaa81134e86e"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `cSFA`。 [sm89_fp8_gemm_1d1d.cuh 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L236)

<a id="args-0df9c9afd4fc27"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `gA`。 [sm89_fp8_gemm_1d1d.cuh 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L214)

<a id="args-77feba3db4fc94"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `gB`。 [sm89_fp8_gemm_1d1d.cuh 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L216)

<a id="args-3e84cf0eeeac6a"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `gSFA`。 [sm89_fp8_gemm_1d1d.cuh 第 224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L224)

<a id="args-c942e8112b9ed2"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `gSFB`。 [sm89_fp8_gemm_1d1d.cuh 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L226)

<a id="args-cdd22b6406f288"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `sA`。 [sm89_fp8_gemm_1d1d.cuh 第 312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L312)

<a id="args-872f7b3ef875b4"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `sB`。 [sm89_fp8_gemm_1d1d.cuh 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L318)

<a id="args-c81a0bab8f31ab"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `sO`。 [sm89_fp8_gemm_1d1d.cuh 第 145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L145)

<a id="args-65e01a1103043f"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `sSFA`。 [sm89_fp8_gemm_1d1d.cuh 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L326)

<a id="args-d1409e380407f4"></a> `AdaBlockwiseGemmKernel`：源 tensor为 `sSFB`。 [sm89_fp8_gemm_1d1d.cuh 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L328)

<a id="args-a3c2b9ae057fa1"></a> `Alpha`：源 tensor为 `gA`。 [sgemm_2.cu 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L110)

<a id="args-f6774ff4ed6ab2"></a> `Alpha`：源 tensor为 `gB`。 [sgemm_2.cu 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L116)

<a id="args-4767a7fe9e4e33"></a> `Alpha`：源 tensor为 `sA`。 [sgemm_sm80.cu 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L178)

<a id="args-041b42bfda1de9"></a> `Alpha`：源 tensor为 `sB`。 [sgemm_sm80.cu 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L183)

<a id="args-52728f953724c3"></a> `Alpha`：源 tensor为 `tAcc_epi`。 [05_mma_tma_epi_sm100.cu 第 414 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L414)

<a id="args-bf8cc4fe17e250"></a> `Alpha`：源 tensor为 `tCtAcc`。 [01_mma_sm100.cu 第 311 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L311)

<a id="args-e6257b26d62931"></a> `AmpereUnpredicatedFprop`：源 tensor为 `sC`。 [ampere_conv_kernel.h 第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L250)

<a id="args-d615ab3f0ec7e5"></a> `Arguments`：源 tensor为 `gA`。 [naive_ws_hgemm_sm8x.cu 第 178 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L178)

<a id="args-3a6dc4d952dcfb"></a> `Arguments`：源 tensor为 `gB`。 [naive_ws_hgemm_sm8x.cu 第 183 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L183)

<a id="args-bbd2b904f07c9a"></a> `Arguments`：源 tensor为 `sA`。 [naive_ws_hgemm_sm8x.cu 第 237 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L237)

<a id="args-bfcd82e4b22d2a"></a> `Arguments`：源 tensor为 `sB`。 [naive_ws_hgemm_sm8x.cu 第 242 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L242)

<a id="args-4d8af000f169fd"></a> `Arguments`：源 tensor为 `sC`。 [naive_ws_hgemm_sm8x.cu 第 312 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L312)

<a id="args-6015e80f2f70c4"></a> `BlockCoord`：源 tensor为 `as_position_independent_swizzle_tensor(sA)`。 [sm120_mma_tma.hpp 第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L480)

<a id="args-56a2be28f2962b"></a> `BlockCoord`：源 tensor为 `as_position_independent_swizzle_tensor(sB)`。 [sm120_mma_tma.hpp 第 486 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L486)

<a id="args-c4dc0bfbef743d"></a> `BlockCoord`：源 tensor为 `as_position_independent_swizzle_tensor(sSFA)`。 [sm120_blockscaled_mma_tma.hpp 第 782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L782)

<a id="args-23313662002811"></a> `BlockCoord`：源 tensor为 `as_position_independent_swizzle_tensor(sSFB)`。 [sm120_blockscaled_mma_tma.hpp 第 792 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L792)

<a id="args-22b09d32bee808"></a> `CheckpointingSsuStorage`：源 tensor为 `smem_A`。 [kernel_checkpointing_ssu.cuh 第 329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L329)

<a id="args-5f7486cd84dc84"></a> `CheckpointingSsuStorage`：源 tensor为 `smem_B_n`。 [kernel_checkpointing_ssu.cuh 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L433)

<a id="args-ccd06c34b4ace3"></a> `CheckpointingSsuStorage`：源 tensor为 `smem_CB`。 [kernel_checkpointing_ssu.cuh 第 557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L557)

<a id="args-61b8e02f72ecd3"></a> `CheckpointingSsuStorage`：源 tensor为 `smem_CB_old`。 [kernel_checkpointing_ssu.cuh 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L771)

<a id="args-5315a9f3eb4a3f"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_A`。 [kernel_checkpointing_ssu_8bit.cuh 第 335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L335)

<a id="args-18dd208bdc5c9f"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_B_n`。 [kernel_checkpointing_ssu_8bit.cuh 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L433)

<a id="args-ce46cd957f70c7"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_CB`。 [kernel_checkpointing_ssu_8bit.cuh 第 829 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L829)

<a id="args-05b7ae3e542498"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_CB_old`。 [kernel_checkpointing_ssu_8bit.cuh 第 1128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1128)

<a id="args-9a1b3fea7ab97c"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_C_k`。 [kernel_checkpointing_ssu_8bit.cuh 第 472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L472)

<a id="args-3e86d9ded33270"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_C_ktiled`。 [kernel_checkpointing_ssu_8bit.cuh 第 974 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L974)

<a id="args-961a4deb366623"></a> `CheckpointingSsuStorage8bit`：源 tensor为 `smem_x_trans_tile`。 [kernel_checkpointing_ssu_8bit.cuh 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L818)

<a id="args-a94bbe5ae9d88b"></a> `CollectiveEpilogue`：源 tensor为 `tStS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 936 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L936)

<a id="args-ad5e47a6c837fb"></a> `CollectiveInverse`：源 tensor为 `sAinv`。 [collective_inverse.hpp 第 920 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L920)

<a id="args-20ae7def27862f"></a> `CollectiveInverse`：源 tensor为 `sC`。 [collective_inverse.hpp 第 918 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L918)

<a id="args-ae818850a989b1"></a> `CollectiveInverse`：源 tensor为 `sDinv`。 [collective_inverse.hpp 第 1000 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1000)

<a id="args-8b0271dfb3c449"></a> `CollectiveInverse`：源 tensor为 `sDinv_m_bcast`。 [collective_inverse.hpp 第 916 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L916)

<a id="args-21c36ba136455a"></a> `CollectiveInverse`：源 tensor为 `sO`。 [collective_inverse.hpp 第 1133 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1133)

<a id="args-914cf3b5761940"></a> `CollectiveInverseTF32`：源 tensor为 `sAinv`。 [collective_inverse.hpp 第 409 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L409)

<a id="args-eea15746635c52"></a> `CollectiveInverseTF32`：源 tensor为 `sC`。 [collective_inverse.hpp 第 407 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L407)

<a id="args-84466e72fc8616"></a> `CollectiveInverseTF32`：源 tensor为 `sDinv`。 [collective_inverse.hpp 第 526 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L526)

<a id="args-48e4205e54faa0"></a> `CollectiveInverseTF32`：源 tensor为 `sDinv_m_bcast`。 [collective_inverse.hpp 第 405 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L405)

<a id="args-1aaec01f4a2b84"></a> `CollectiveInverseTF32`：源 tensor为 `sO`。 [collective_inverse.hpp 第 734 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L734)

<a id="args-1547f4220b47a0"></a> `CollectiveLoadTma`：源 tensor为 `g`。 [fmha_collective_load.hpp 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L113)

<a id="args-8d26bc0595c6d7"></a> `CollectiveLoadVector`：源 tensor为 `g`。 [load_predicated.hpp 第 138 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L138)

<a id="args-37ebfc581e8d4c"></a> `CollectiveLoadVector`：源 tensor为 `make_identity_tensor(Shape<Int<BlkSeqQ>, _1>{})`。 [load_predicated.hpp 第 129 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L129)

<a id="args-bf1cea1bc7d909"></a> `ConsumerStoreCallbacks`：源 tensor为 `args.cD`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1598)

<a id="args-d1bab61086e971"></a> `ConsumerStoreCallbacks`：源 tensor为 `gRow`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1594)

<a id="args-736942bd7f7124"></a> `ConsumerStoreCallbacks`：源 tensor为 `sAlpha`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L460)

<a id="args-25d952025ddbda"></a> `ConsumerStoreCallbacks`：源 tensor为 `sAux_epi`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 435 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L435)

<a id="args-9d4573b0c8c2ea"></a> `ConsumerStoreCallbacks`：源 tensor为 `sBias`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 461 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L461)

<a id="args-108004249369e1"></a> `ConsumerStoreCallbacks`：源 tensor为 `sColAlpha`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 464 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L464)

<a id="args-f94f511fbc2ab7"></a> `ConsumerStoreCallbacks`：源 tensor为 `sColBias`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 465 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L465)

<a id="args-638f87df4a4d80"></a> `ConsumerStoreCallbacks`：源 tensor为 `sInvStddev`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 463 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L463)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
