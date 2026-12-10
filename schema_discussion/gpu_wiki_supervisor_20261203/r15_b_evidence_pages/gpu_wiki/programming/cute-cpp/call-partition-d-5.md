# partition_D · 调用时的参数与作用域（5）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-50a952d6941ddb"></a> `ProblemShape`：目标 tensor为 `tStS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 531 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L531)

<a id="args-f28f632f016f70"></a> `ProblemShape_MNKL`：目标 tensor为 `sB`。 [sm100_mma_mixed_tma_cpasync_warpspecialized.hpp 第 606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L606)

<a id="args-0ab1fc2211c04f"></a> `ProducerLoadCallbacks`：目标 tensor为 `sAux_epi`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L369)

<a id="args-f5927bbe36b55e"></a> `QLoader`：目标 tensor为 `sQ`。 [load_q.cuh 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L84)

<a id="args-d9f556cd7c6497"></a> `QLoader`：目标 tensor为 `sSFQ`。 [load_q.cuh 第 88 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L88)

<a id="args-79e97f86f1bca0"></a> `ResidueMNK`：目标 tensor为 `cDt`。 [sm70_epilogue_vectorized.hpp 第 354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L354)

<a id="args-1f1a91cef42ed2"></a> `ResidueMNK`：目标 tensor为 `gBiast`。 [sm70_epilogue_vectorized.hpp 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L343)

<a id="args-d46031bd327487"></a> `ResidueMNK`：目标 tensor为 `gCt`。 [sm70_epilogue_vectorized.hpp 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L341)

<a id="args-12b66f2165a61f"></a> `ResidueMNK`：目标 tensor为 `gDt`。 [sm70_epilogue_vectorized.hpp 第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L342)

<a id="args-a0d40940b8b0bc"></a> `ResidueMNK`：目标 tensor为 `sA`。 [sm70_mma_twostage.hpp 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L193)

<a id="args-730d76d903c7b0"></a> `ResidueMNK`：目标 tensor为 `sAcc`。 [sm70_epilogue_vectorized.hpp 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L329)

<a id="args-c936bdd7b5eeac"></a> `ResidueMNK`：目标 tensor为 `sB`。 [sm70_mma_twostage.hpp 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L195)

<a id="args-053096bfe8eb72"></a> `ResidueMNK`：目标 tensor为 `sC`。 [sm70_epilogue_vectorized.hpp 第 212 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L212)

<a id="args-05d3cd70634886"></a> `RingState`：目标 tensor为 `tma_gO(_, _, col_base/64 + (D_V/4)/64)`。 [kernel.cuh 第 381 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L381)

<a id="args-edb067dc2e3370"></a> `RingState`：目标 tensor为 `tma_gO(_, _, col_base/64)`。 [kernel.cuh 第 374 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L374)

<a id="args-6416497dde9848"></a> `Rotary`：目标 tensor为 `cR`。 [rotary.h 第 174 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L174)

<a id="args-908c0e294f0cc4"></a> `Rotary`：目标 tensor为 `cute::make_identity_tensor(Shape<Int<kBlockMN>, Int<kHeadDim / 2>>{})`。 [rotary.h 第 118 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L118)

<a id="args-48a4de9254fe34"></a> `SharedStorage`：目标 tensor为 `gB`。 [tma_store_testbed.hpp 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L86)

<a id="args-47eed29f3aebdd"></a> `SharedStorage`：目标 tensor为 `sA`。 [tma_load_testbed.hpp 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L89)

<a id="args-613fa553ce72eb"></a> `SharedStorage`：目标 tensor为 `sB`。 [kernel_impl.cuh 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L187)

<a id="args-61d9daedd8e515"></a> `SharedStorage`：目标 tensor为 `sSFA`。 [kernel_impl.cuh 第 139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L139)

<a id="args-3a1a25fa0acbb8"></a> `SharedStorage`：目标 tensor为 `sSFB`。 [kernel_impl.cuh 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L140)

<a id="args-9447ef013c6baf"></a> `SharedStorage`：目标 tensor为 `tCcC`。 [tgv_gemm.cuh 第 725 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L725)

<a id="args-ecafbed8d3cf5c"></a> `SharedStorage`：目标 tensor为 `tCgBias`。 [tgv_gemm.cuh 第 746 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L746)

<a id="args-e0b35d1545c73b"></a> `SharedStorage`：目标 tensor为 `tCgC`。 [tgv_gemm.cuh 第 688 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L688)

<a id="args-47ea9ba0e10ab2"></a> `SmemCopyLdOpC`：目标 tensor为 `sC`。 [cooperative_gemm.hpp 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L154)

<a id="args-1732b319cf0895"></a> `SmemSwizzle`：目标 tensor为 `sState`。 [kernel_checkpointing_ssu_common.cuh 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L425)

<a id="args-3b3048e53a17a1"></a> `SmemSwizzle`：目标 tensor为 `s_full`。 [kernel_checkpointing_ssu_common.cuh 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L378)

<a id="args-b60f08c80900be"></a> `SmemTransposeFP8_64x64`：目标 tensor为 `s_out`。 [kernel_traits.cuh 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L133)

<a id="args-d8f473619145e0"></a> `SrcTensor`：目标 tensor为 `sK`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L236)

<a id="args-87926f0ceb7403"></a> `SrcTensor`：目标 tensor为 `sQ`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L183)

<a id="args-ce6719d4edbf87"></a> `SrcTensor`：目标 tensor为 `sV`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L262)

<a id="args-94254c357b1d5d"></a> `TensorA`：目标 tensor为 `tAcc_epi`。 [sm100_mma_warpspecialized_emulated.hpp 第 934 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L934)

<a id="args-1fe44482fc340f"></a> `TensorMapC`：目标 tensor为 `sC_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L534)

<a id="args-d8fb1faaaa2ad3"></a> `TensorMapC`：目标 tensor为 `sC_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L501)

<a id="args-d9f732249bd0c1"></a> `TensorMapC`：目标 tensor为 `sC_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 500 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L500)

<a id="args-6f0c5662cd1f37"></a> `TensorMapD`：目标 tensor为 `flat_divide(cD, EpilogueTile{})`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 746 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L746)

<a id="args-e2d2babc1eaf74"></a> `TensorMapD`：目标 tensor为 `flat_divide(cD_mn, EpilogueTile{})`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 764 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L764)

<a id="args-706730318ed6e4"></a> `TensorMapD`：目标 tensor为 `gD_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 758 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L758)

<a id="args-082a69f8f8d721"></a> `TensorMapD`：目标 tensor为 `gD_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 733 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L733)

<a id="args-417dc3414c63ad"></a> `TensorMapD`：目标 tensor为 `gD_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 731 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L731)

<a id="args-da7c1b48d6662b"></a> `TensorMapD`：目标 tensor为 `sD_epi`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 742 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L742)

<a id="args-8fa5de7aa14504"></a> `TensorMapD`：目标 tensor为 `sD_epi(_,_,_0{})`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 703 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L703)

<a id="args-b1434fc7012575"></a> `TensorMapD`：目标 tensor为 `sD_imag_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 726 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L726)

<a id="args-86ba56203466f9"></a> `TensorMapD`：目标 tensor为 `sD_imag_epi(_,_,_0{})`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 690 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L690)

<a id="args-7f97cd87351e82"></a> `TensorMapD`：目标 tensor为 `sD_real_epi`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 725 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L725)

<a id="args-3cc98dbc85ef17"></a> `TensorMapD`：目标 tensor为 `sD_real_epi(_,_,_0{})`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 688 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L688)

<a id="args-4852d18cb2090e"></a> `TensorMaps`：目标 tensor为 `tCtSFA_compact`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 864 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L864)

<a id="args-ce465bdc333727"></a> `TensorMaps`：目标 tensor为 `tCtSFB_compact`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 870 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L870)

<a id="args-477e8abe303061"></a> `TensorStorage`：目标 tensor为 `flat_divide(sX_epi, EpilogueTile{})`。 [sm90_ssd_epilogue.hpp 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L552)

<a id="args-73394ec3b0318e"></a> `TensorStorage`：目标 tensor为 `flat_divide(sZ_epi, EpilogueTile{})`。 [sm90_ssd_epilogue.hpp 第 560 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L560)

<a id="args-f19bd34375f806"></a> `TensorStorage`：目标 tensor为 `sB`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L426)

<a id="args-a3f6536e44bafd"></a> `TensorStorage`：目标 tensor为 `sC`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 438 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L438)

<a id="args-f518202cd42db1"></a> `TensorStorage`：目标 tensor为 `sP`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 973 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L973)

<a id="args-5ba1680d26d268"></a> `TensorStorage`：目标 tensor为 `sP(_,_,_0{})`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L806)

<a id="args-34c95f92aa3a68"></a> `TensorStorage`：目标 tensor为 `sS`。 [mixed_input_utils.hpp 第 1119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1119)

<a id="args-351e75aa1e8fd9"></a> `TensorStorage`：目标 tensor为 `sX`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L316)

<a id="args-7356bae3aa4998"></a> `TensorStorage`：目标 tensor为 `sY_epi`。 [sm90_ssd_epilogue.hpp 第 546 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L546)

<a id="args-62b624b220bd8c"></a> `TensorStorage`：目标 tensor为 `sZ`。 [mixed_input_utils.hpp 第 1130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1130)

<a id="args-10e41daff91c96"></a> `TensorStorage`：目标 tensor为 `tBtB`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 867 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L867)

<a id="args-e151331abd5d54"></a> `TensorStorageEpi`：目标 tensor为 `sO`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 1192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L1192)

<a id="args-5eb1ac65237ee3"></a> `TensorStorageEpi`：目标 tensor为 `tScS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 999 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L999)

<a id="args-574509273e96c0"></a> `TensorTransposedSmemB`：目标 tensor为 `flatten(s_tile_transposed(_, make_coord(warp_tile_coord[warp_tile][0], warp_tile_coord[warp_tile][1])))`。 [sm90_wgmma_transpose.hpp 第 439 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L439)

<a id="args-414d56746c903f"></a> `TensorTransposedSmemB`：目标 tensor为 `gmma_sB(_,_,read_stage)`。 [sm90_wgmma_transpose.hpp 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L211)

<a id="args-e2c6d1e39f0c76"></a> `ThrCopy`：目标 tensor为 `DTensor&& dtensor`。 [copy_atom.hpp 第 378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L378)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
