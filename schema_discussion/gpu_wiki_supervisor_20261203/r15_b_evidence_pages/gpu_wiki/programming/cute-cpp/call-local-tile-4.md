# local_tile · 调用时的参数与作用域（4）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f5e31f62686697"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_padded * kHeadDim), mdKaccum)`，tile为 `Shape<Int<kBlockN * kHeadDim>>{}`，tile 坐标为 `make_coord(n_block)`。 [epilogue_bwd.hpp 第 436 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L436)

<a id="args-c7555dd9cdec92"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_padded * kHeadDim), mdQaccum)`，tile为 `Shape<Int<kBlockM * kHeadDim>>{}`，tile 坐标为 `make_coord(m_block)`。 [flash_bwd_postprocess_kernel.h 第 177 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L177)

<a id="args-eac38409089c69"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_padded * kHeadDim), mdVaccum)`，tile为 `Shape<Int<kBlockN * kHeadDim>>{}`，tile 坐标为 `make_coord(n_block)`。 [epilogue_bwd.hpp 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L437)

<a id="args-d7bc6296c1730f"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q, _0{}), mQ)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_bwd_sm80.hpp 第 432 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L432)

<a id="args-0ac4d9f4695219"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q, _0{}), mQ)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 660 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L660)

<a id="args-23a8e0dbf8bb8e"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q, _0{}), mQv)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK_QV{})`，模式投影为 `make_coord(m_block, _0{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 680 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L680)

<a id="args-c2a4887b601463"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q, _0{}), mdO)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_bwd_sm80.hpp 第 433 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L433)

<a id="args-4ac346cf5a5add"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q_padded * kHeadDim), mdQaccum)`，tile为 `Shape<Int<kBlockM * kHeadDim>>{}`，tile 坐标为 `make_coord(_)`。 [mainloop_bwd_sm80.hpp 第 438 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L438)

<a id="args-63c3de2ce5121c"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q_padded), mLSE)`，tile为 `select<0>(TileShape_MNK{})`，tile 坐标为 `make_coord(_)`。 [mainloop_bwd_sm80.hpp 第 436 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L436)

<a id="args-a95e766c4ecee6"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_q_padded), mdPsum)`，tile为 `select<0>(TileShape_MNK{})`，tile 坐标为 `make_coord(_)`。 [mainloop_bwd_sm80.hpp 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L437)

<a id="args-c33a783ad58b41"></a> `Params`：原 tensor为 `gK`，tile为 `select<1`，tile 坐标为 `2>(TileShape_QKD{})`，模式投影为 `make_coord(_, _0{})`。 [sparse_mainloop.cuh 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L237)

<a id="args-7643761dbb131c"></a> `Params`：原 tensor为 `gV`，tile为 `select<2`，tile 坐标为 `1>(TileShape_PDV{})`，模式投影为 `make_coord(_, _0{})`。 [sparse_mainloop.cuh 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L242)

<a id="args-ddae9334395dd4"></a> `Params`：原 tensor为 `mA_imag_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L556)

<a id="args-ab316c12c79515"></a> `Params`：原 tensor为 `mA_mk`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_implicit_gemm_gmma_ss_warpspecialized.hpp 第 534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L534)

<a id="args-0f5e984516745d"></a> `Params`：原 tensor为 `mA_mk`，tile为 `blk_shape`，tile 坐标为 `take<0`，模式投影为 `3>(blk_coord_mnkl)`，`Step<_1`，`X`，`_1>{}`。 [sm70_gemm.hpp 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L224)

<a id="args-a80e1c61d804b5"></a> `Params`：原 tensor为 `mA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L294)

<a id="args-bbf211366fd7cb"></a> `Params`：原 tensor为 `mA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm120_mma_tma.hpp 第 325 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L325)

<a id="args-30d344791b314f"></a> `Params`：原 tensor为 `mA_mkl`，tile为 `blk_shape`，tile 坐标为 `blk_coord`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_gemm_tma.hpp 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L246)

<a id="args-b0aa40984f25ee"></a> `Params`：原 tensor为 `mA_mkl`，tile为 `blk_shape`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [gather_gemm.hpp 第 318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L318)

<a id="args-b7121375d0bc88"></a> `Params`：原 tensor为 `mA_mkl`，tile为 `replace<2>(TileShape{}, _384{})`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 607 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L607)

<a id="args-404146313f2118"></a> `Params`：原 tensor为 `mA_real_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L555)

<a id="args-f2fdfc6512a45c"></a> `Params`：原 tensor为 `mAux_xkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 308 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L308)

<a id="args-388242304a8b8f"></a> `Params`：原 tensor为 `mAux_xkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L302)

<a id="args-9e478f4a7f30d2"></a> `Params`：原 tensor为 `mB_imag_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 559 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L559)

<a id="args-1dc15445ab245f"></a> `Params`：原 tensor为 `mB_mkl`，tile为 `TileShapeIntraBMM1{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 381 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L381)

<a id="args-cae5673b84f2fd"></a> `Params`：原 tensor为 `mB_nk`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm90_implicit_gemm_gmma_ss_warpspecialized.hpp 第 535 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L535)

<a id="args-a8b317d3895ef6"></a> `Params`：原 tensor为 `mB_nk`，tile为 `blk_shape`，tile 坐标为 `take<0`，模式投影为 `3>(blk_coord_mnkl)`，`Step< X`，`_1`，`_1>{}`。 [sm70_gemm.hpp 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L225)

<a id="args-e81fa2fc0ac731"></a> `Params`：原 tensor为 `mB_nkl`，tile为 `TileShapeB{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm120_sparse_mma_tma.hpp 第 482 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L482)

<a id="args-8a132070bb53f6"></a> `Params`：原 tensor为 `mB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L296)

<a id="args-e11a71a1a79d5e"></a> `Params`：原 tensor为 `mB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm120_mma_tma.hpp 第 326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L326)

<a id="args-f13f0511d70a15"></a> `Params`：原 tensor为 `mB_nkl`，tile为 `blk_shape`，tile 坐标为 `blk_coord`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm90_gemm_tma.hpp 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L247)

<a id="args-b3b020183f7d84"></a> `Params`：原 tensor为 `mB_nkl`，tile为 `blk_shape`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [gather_gemm.hpp 第 319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L319)

<a id="args-bdacbf1bd63ec6"></a> `Params`：原 tensor为 `mB_nkl`，tile为 `replace<2>(TileShape{}, _384{})`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 608 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L608)

<a id="args-ee8e09cb37570c"></a> `Params`：原 tensor为 `mB_real_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_warpspecialized_planar_complex.hpp 第 558 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L558)

<a id="args-e56ba13fb29cc5"></a> `Params`：原 tensor为 `mC_mkl`，tile为 `TileShapeIntraBMM1{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L494)

<a id="args-45be2bf8f62f5f"></a> `Params`：原 tensor为 `mD0`，tile为 `take<0`，tile 坐标为 `2>(TileShape{})`，模式投影为 `make_coord(m, n, l)`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L326)

<a id="args-a7bea300788e39"></a> `Params`：原 tensor为 `mDK`，tile为 `TileShapeDSQ{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 994 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L994)

<a id="args-a59cdb8fe21de7"></a> `Params`：原 tensor为 `mDO`，tile为 `TileShapeDOV{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 475 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L475)

<a id="args-a9af9f60573b79"></a> `Params`：原 tensor为 `mDO`，tile为 `TileShapeVDO{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L474)

<a id="args-2fe9476e6e940f"></a> `Params`：原 tensor为 `mDQ`，tile为 `TileShapeKQ{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1436 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1436)

<a id="args-318a77d7d6a92e"></a> `Params`：原 tensor为 `mDQ`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 1411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1411)

<a id="args-aa1978db0976c7"></a> `Params`：原 tensor为 `mDQ_full`，tile为 `TileShapeMD{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`Underscore>{}`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L525)

<a id="args-fa2051491a9488"></a> `Params`：原 tensor为 `mDS(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `1>(TileShape_MNK{})`，模式投影为 `make_coord(_0{}, _)`。 [mainloop.cuh 第 400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L400)

<a id="args-5e31586003a3f5"></a> `Params`：原 tensor为 `mDS(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `1>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _)`。 [mainloop.cuh 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L397)

<a id="args-1ddfaf19ae4ff5"></a> `Params`：原 tensor为 `mDV`，tile为 `TileShapePDO{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1004 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1004)

<a id="args-d7e0d1e4f05da8"></a> `Params`：原 tensor为 `mD_mc`，tile为 `take<0`，tile 坐标为 `2>(TileShape{})`，模式投影为 `make_coord(m, n, l)`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L240)

<a id="args-06d2d914a310d6"></a> `Params`：原 tensor为 `mE_mkl`，tile为 `TileShapeE{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_sparse_mma_warpspecialized.hpp 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L662)

<a id="args-f273e98430bbd7"></a> `Params`：原 tensor为 `mE_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm120_sparse_mma_tma.hpp 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L483)

<a id="args-8266d2c19cc705"></a> `Params`：原 tensor为 `mK`，tile为 `TileShapeKQ{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 471 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L471)

<a id="args-b01fee9044b550"></a> `Params`：原 tensor为 `mK`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 472 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L472)

<a id="args-954c310637082c"></a> `Params`：原 tensor为 `mK`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm80.hpp 第 350 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L350)

<a id="args-0379c39b6fd4cf"></a> `Params`：原 tensor为 `mK(_, _, bidh, bidb)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop.cuh 第 391 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L391)

<a id="args-bcc938393efc96"></a> `Params`：原 tensor为 `mK_kdl`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L208)

<a id="args-f66603102affad"></a> `Params`：原 tensor为 `mLSE`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [epilogue_fwd.hpp 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L435)

<a id="args-0d0bb2d04ef062"></a> `Params`：原 tensor为 `mLSE`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [fmha_epilogue.hpp 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue.hpp#L112)

<a id="args-5b8df1bcca6ed9"></a> `Params`：原 tensor为 `mLSE(_, bidh, bidb)`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [epilogue.cuh 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L190)

<a id="args-fb87c73edddcc1"></a> `Params`：原 tensor为 `mO`，tile为 `select<0`，tile 坐标为 `1>(TileShape_MNK_PV{})`，模式投影为 `make_coord(m_block, _0{})`。 [epilogue_fwd.hpp 第 313 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L313)

<a id="args-fe85209e715f7e"></a> `Params`：原 tensor为 `mO(_, _, bidh, bidb)`，tile为 `TileShape_O{}`，tile 坐标为 `make_coord(m_block * StoreTilesPerMBlock + store_m_subtile, _0{})`。 [epilogue.cuh 第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L168)

<a id="args-db92370a305352"></a> `Params`：原 tensor为 `mO(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [epilogue.cuh 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L186)

<a id="args-817121fc2daf12"></a> `Params`：原 tensor为 `mO_qdl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L187)

<a id="args-8896cd8f73a813"></a> `Params`：原 tensor为 `mOpartial`，tile为 `select<0`，tile 坐标为 `1>(TileShape_MNK_PV{})`，模式投影为 `make_coord(m_block, _0{})`。 [epilogue_fwd.hpp 第 366 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L366)

<a id="args-de725e1264714b"></a> `Params`：原 tensor为 `mQ`，tile为 `TileShapeKQ{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 472 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L472)

<a id="args-9a67eda2c936ac"></a> `Params`：原 tensor为 `mQ`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 473 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L473)

<a id="args-a911205cf91027"></a> `Params`：原 tensor为 `mQ`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [mainloop_fwd_sm80.hpp 第 348 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L348)

<a id="args-eda112c964730b"></a> `Params`：原 tensor为 `mQ(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [mainloop.cuh 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L389)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
