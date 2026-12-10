# local_tile · 调用时的参数与作用域（6）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ffd33882c4cee1"></a> `TensorMaps`：原 tensor为 `mB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 714 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L714)

<a id="args-2b74f31b30eceb"></a> `TensorMaps`：原 tensor为 `mSFA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 752 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L752)

<a id="args-b71f70f7ca3e86"></a> `TensorMaps`：原 tensor为 `mSFB_nkl`，tile为 `TileShape_SF{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 753 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L753)

<a id="args-82675b6a98f138"></a> `TensorStorage`：原 tensor为 `mP_mn`，tile为 `take<1`，tile 坐标为 `3>(TileShape{})`，模式投影为 `make_coord(_,_,blk_coord)`。 [sm90_ssd_epilogue.hpp 第 758 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L758)

<a id="args-b36479cc7af992"></a> `TensorStorage`：原 tensor为 `mY_mn`，tile为 `take<0`，tile 坐标为 `2>(TileShape{})`，模式投影为 `make_coord(_,_,_)`。 [sm90_ssd_epilogue.hpp 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L373)

<a id="args-4c2579e0fed17a"></a> `ThrLayout`：原 tensor为 `gmem_op_dq`，tile为 `blk_shape`，tile 坐标为 `blk_coord`。 [mixed_dtype_utils.hpp 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L91)

<a id="args-4fba77a3020206"></a> `ThrLayout`：原 tensor为 `gmem_op_q`，tile为 `blk_shape`，tile 坐标为 `blk_coord`。 [mixed_dtype_utils.hpp 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L94)

<a id="args-13c47ba7c79454"></a> `ThrLayout`：原 tensor为 `gmem_scale_broadcasted`，tile为 `blk_shape`，tile 坐标为 `blk_coord`。 [mixed_dtype_utils.hpp 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L92)

<a id="args-53d503b832fb86"></a> `ThrLayout`：原 tensor为 `gmem_zero_broadcasted`，tile为 `blk_shape`，tile 坐标为 `blk_coord`。 [mixed_dtype_utils.hpp 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L93)

<a id="args-bf68abf37a9e13"></a> `ThrLayout`：原 tensor为 `pred_id`，tile为 `blk_shape`，tile 坐标为 `blk_coord`。 [mixed_dtype_utils.hpp 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L110)

<a id="args-b0f060eda2e1b8"></a> `TiledBMM1`：原 tensor为 `mQ`，tile为 `make_shape(make_shape(Int<CTA_qHLocal>{}, Int<CTA_qL>{}), Int<CTA_dH>{})`，tile 坐标为 `make_coord(make_coord(work_tile_info.qHLocal_idx, work_tile_info.qL_idx), _, work_tile_info.kvH_idx, work_tile_info.BS_idx)`。 [tgv_gqa.cuh 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L533)

<a id="args-cd859b3cb9c6ea"></a> `TiledBMM2`：原 tensor为 `coordK`，tile为 `make_shape(Int<CTA_kvL>{}, Int<CTA_dH>{})`，tile 坐标为 `make_coord(_, work_tile_info.dH_idx, work_tile_info.kvH_idx, work_tile_info.BS_idx)`。 [tgv_gqa.cuh 第 985 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L985)

<a id="args-99eb89b7a571e4"></a> `TiledBMM2`：原 tensor为 `gO`，tile为 `make_shape(Int<CTA_dH>{}, Int<CTA_qHLocal * CTA_qL / NumReductionCTA>{})`，tile 坐标为 `make_coord(0, rank)`。 [tgv_gqa.cuh 第 1137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1137)

<a id="args-b869e6f88bfbf2"></a> `TiledBMM2`：原 tensor为 `mK`，tile为 `make_shape(Int<CTA_kvL>{}, Int<CTA_dH>{})`，tile 坐标为 `make_coord(_, 0, work_tile_info.kvH_idx, work_tile_info.BS_idx)`。 [tgv_gqa.cuh 第 640 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L640)

<a id="args-a8d01ba62c4cb2"></a> `TiledBMM2`：原 tensor为 `mO`，tile为 `make_shape(Int<CTA_dH>{}, make_shape(Int<CTA_qHLocal>{}, Int<CTA_qL>{}))`，tile 坐标为 `make_coord(work_tile_info.dH_idx, make_coord(work_tile_info.qHLocal_idx, work_tile_info.qL_idx), work_tile_info.kvH_idx, work_tile_info.BS_idx)`。 [tgv_gqa.cuh 第 783 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L783)

<a id="args-ee0ca03b5ee485"></a> `TiledBMM2`：原 tensor为 `mSink`，tile为 `make_shape(make_shape(Int<CTA_qHLocal>{}, Int<CTA_qL>{}), Int<1>{})`，tile 坐标为 `make_coord(make_coord(work_tile_info.qHLocal_idx, work_tile_info.qL_idx), work_tile_info.kvH_idx)`。 [tgv_gqa.cuh 第 1170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1170)

<a id="args-9da2cafe9dd1ac"></a> `TiledBMM2`：原 tensor为 `mV`，tile为 `make_shape(Int<CTA_dH>{}, Int<CTA_kvL>{})`，tile 坐标为 `make_coord(work_tile_info.dH_idx, _, work_tile_info.kvH_idx, work_tile_info.BS_idx)`。 [tgv_gqa.cuh 第 672 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L672)

<a id="args-91bd4b2312a03e"></a> `TiledCopy`：原 tensor为 `coordCD`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 409 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L409)

<a id="args-9c59f7b5762ccc"></a> `TiledCopy`：原 tensor为 `coordD`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_array_nosmem.hpp 第 452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L452)

<a id="args-a05c50cedfab8e"></a> `TiledCopy`：原 tensor为 `mC`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L398)

<a id="args-8eb7c4459a4a8a"></a> `TiledCopy`：原 tensor为 `mD`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L399)

<a id="args-d4c4c32bb11a3b"></a> `TiledCopy`：原 tensor为 `mT`，tile为 `take<0`，tile 坐标为 `2>(tile_shape_mnk)`，模式投影为 `coord_shape`。 [sm90_visitor_tma_warpspecialized.hpp 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L106)

<a id="args-61dca10da5bd92"></a> `TiledCopy`：原 tensor为 `mT`，tile为 `take<0`，tile 坐标为 `2>(tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm90_visitor_tma_warpspecialized.hpp 第 102 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L102)

<a id="args-27758909bf3462"></a> `TiledCopyT2R`：原 tensor为 `mD`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1012 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1012)

<a id="args-c124c460146d45"></a> `TiledCopyT2R`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `make_coord(m_coord, n_coord)`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1065 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1065)

<a id="args-1ba6af37e73984"></a> `TiledMma`：原 tensor为 `mC`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `coord_shape`。 [sm90_epilogue_tma_warpspecialized.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L451)

<a id="args-27ed0f2cf4c244"></a> `TiledMma`：原 tensor为 `mC`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_tma_warpspecialized.hpp 第 485 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L485)

<a id="args-8bfc689514c484"></a> `TiledMma`：原 tensor为 `mC_imag`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L411)

<a id="args-cdf3904cbca8f5"></a> `TiledMma`：原 tensor为 `mC_real`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L410)

<a id="args-889f143ba1449d"></a> `TiledMma`：原 tensor为 `mD`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `coord_shape`。 [sm90_epilogue_tma_warpspecialized.hpp 第 573 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L573)

<a id="args-39a333a1e55eb3"></a> `TiledMma`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `make_coord(m_coord, n_coord)`。 [sm90_epilogue_tma_warpspecialized.hpp 第 651 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L651)

<a id="args-2978385254f619"></a> `TmaAtomV`：原 tensor为 `mK`，tile为 `make_shape(Int<Page_Size>{}, Int<CTA_dH>{})`，tile 坐标为 `make_coord(0, 0, _, work_tile_info.kvH_idx)`。 [tgv_gqa_paged.cuh 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L249)

<a id="args-3df883484b23cb"></a> `TmaAtomV`：原 tensor为 `mV`，tile为 `make_shape(Int<CTA_dH>{}, Int<Page_Size>{})`，tile 坐标为 `make_coord(0, 0, _, work_tile_info.kvH_idx)`。 [tgv_gqa_paged.cuh 第 274 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L274)

<a id="args-20d2a5836a7e35"></a> `TmaParams`：原 tensor为 `cute::domain_offset(make_coord(token_offset_cur, _0{}), mKg)`，tile为 `Shape<Int<TileT>`，tile 坐标为 `Int<TileK>>{}`，模式投影为 `make_coord(_0{}, _0{})`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 483 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L483)

<a id="args-06ab2b0b137200"></a> `TmaParams`：原 tensor为 `cute::domain_offset(make_coord(token_offset_cur, _0{}), mO)`，tile为 `select<0`，tile 坐标为 `1>(TileShapeKK{})`，模式投影为 `make_coord(_0{}, _0{})`。 [kda_fwd_intra_mainloop_sm100.hpp 第 802 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L802)

<a id="args-84e52345824882"></a> `TmaParams`：原 tensor为 `cute::domain_offset(make_coord(token_offset_cur, _0{}), mQg)`，tile为 `Shape<Int<TileT>`，tile 坐标为 `Int<TileK>>{}`，模式投影为 `make_coord(_0{}, _0{})`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 596 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L596)

<a id="args-ad3b0278509b42"></a> `TmaParams`：原 tensor为 `mA(_, _, head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileT>{})`，tile 坐标为 `make_coord(tile_idx, _0{})`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 943 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L943)

<a id="args-0af0133fff38b5"></a> `TmaParams`：原 tensor为 `mG(_, _, head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, i_k)`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 969 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L969)

<a id="args-ae7877c09f0d5b"></a> `TmaParams`：原 tensor为 `mG(_, _, head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, k_idx)`。 [kda_fwd_intra_mainloop_sm100.hpp 第 746 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L746)

<a id="args-bc1b62215b6b80"></a> `TmaParams`：原 tensor为 `mK(_, _, qk_head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, i_k)`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 965 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L965)

<a id="args-3f99fd6447095a"></a> `TmaParams`：原 tensor为 `mK(_, _, qk_head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, k_idx)`。 [kda_fwd_intra_mainloop_sm100.hpp 第 744 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L744)

<a id="args-d5d06f91c5271a"></a> `TmaParams`：原 tensor为 `mQ(_, _, qk_head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, i_k)`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 993 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L993)

<a id="args-3432f67d2891be"></a> `TmaParams`：原 tensor为 `mQ(_, _, qk_head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, k_idx)`。 [kda_fwd_intra_mainloop_sm100.hpp 第 748 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L748)

<a id="args-890b690446da0e"></a> `TmaParams`：原 tensor为 `mV(_, _, head_idx)`，tile为 `make_shape(Int<TileT>{}, Int<TileK>{})`，tile 坐标为 `make_coord(tile_idx, i_k)`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 967 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L967)

<a id="args-50384e68e3840d"></a> `TmaParams`：原 tensor为 `sOutputBuf`，tile为 `Shape<_64`，tile 坐标为 `_256>{}`，模式投影为 `make_coord(_0{}, warpgroup_idx)`。 [config.h 第 202 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L202)

<a id="args-2b9a192527e21a"></a> `VLoader`：原 tensor为 `mSFVt(_, _, bidh, bidb)`，tile为 `make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}))`，tile 坐标为 `make_coord(_0{}, _)`。 [load_v.cuh 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L83)

<a id="args-32ec5c3d630387"></a> `VLoader`：原 tensor为 `mVt(_, _, bidh, bidb)`，tile为 `make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}))`，tile 坐标为 `make_coord(_0{}, _)`。 [load_v.cuh 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L80)

<a id="args-7003e81a115398"></a> `VShape`：原 tensor为 `mA`，tile为 `cta_tile`，tile 坐标为 `cta_coord`。 [copy_traits_sm90_tma.hpp 第 1315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1315)

<a id="args-9d6fdd5f7ffa7f"></a> `ValLayout`：原 tensor为 `D`，tile为 `TileShape{}`，tile 坐标为 `make_coord(blockIdx.x, _, blockIdx.z)`。 [mixed_dtype_utils.hpp 第 456 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L456)

<a id="args-1d86c6047aae11"></a> `ValLayout`：原 tensor为 `S`，tile为 `TileShape{}`，tile 坐标为 `make_coord(blockIdx.x, _, blockIdx.z)`。 [mixed_dtype_utils.hpp 第 455 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L455)

<a id="args-adaba4774ceb50"></a> `has_decay`：原 tensor为 `smem_B`，tile为 `make_tile(Int<N_HALF>{}, Int<K_TILE>{})`，tile 坐标为 `make_coord(warp, _)`。 [kernel_checkpointing_ssu_common.cuh 第 903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L903)

<a id="args-4baca7a0678852"></a> `has_decay`：原 tensor为 `smem_B`，tile为 `make_tile(Int<N_TILE>{}, Int<K_TILE>{})`，tile 坐标为 `make_coord(_, _)`。 [kernel_checkpointing_ssu_common.cuh 第 1378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1378)

<a id="args-056abb2e86d29d"></a> `has_decay`：原 tensor为 `smem_C`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<K_TILE>{})`，tile 坐标为 `make_coord(_0{}, _)`。 [kernel_checkpointing_ssu_common.cuh 第 895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L895)

<a id="args-ccb2bec6696129"></a> `has_decay`：原 tensor为 `smem_CB`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<N_HALF>{})`，tile 坐标为 `make_coord(_0{}, CB_OLD_TILE_BASE + sub_warp)`。 [kernel_checkpointing_ssu_common.cuh 第 1063 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1063)

<a id="args-3a4af4ced4d632"></a> `has_decay`：原 tensor为 `smem_CB`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<N_HALF>{})`，tile 坐标为 `make_coord(_0{}, warp)`。 [kernel_checkpointing_ssu_common.cuh 第 942 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L942)

<a id="args-573a23c9ff8460"></a> `has_decay`：原 tensor为 `smem_old_B`，tile为 `make_tile(Int<N_HALF>{}, Int<K_TILE>{})`，tile 坐标为 `make_coord(sub_warp, _)`。 [kernel_checkpointing_ssu_common.cuh 第 1019 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1019)

<a id="args-54239d9bcc96cf"></a> `has_decay`：原 tensor为 `smem_old_x_trans`，tile为 `make_tile(Int<N_TILE>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(n, _0{})`。 [kernel_checkpointing_ssu_common.cuh 第 1291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1291)

<a id="args-dd4ec1fdd4e17f"></a> `has_decay`：原 tensor为 `smem_x`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<N_TILE>{})`，tile 坐标为 `make_coord(_0{}, n)`。 [kernel_checkpointing_ssu_common.cuh 第 1309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1309)

<a id="args-abc0d89e1d4b1f"></a> `has_decay`：原 tensor为 `smem_x_trans`，tile为 `make_tile(Int<N_TILE>{}, Int<NPREDICTED_PAD_MMA_M>{})`，tile 坐标为 `make_coord(n, _0{})`。 [kernel_checkpointing_ssu_common.cuh 第 1263 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1263)

<a id="args-eaa8ff54ac0158"></a> `has_decay`：原 tensor为 `smem_z`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<N_TILE>{})`，tile 坐标为 `make_coord(_0{}, n)`。 [kernel_checkpointing_ssu_common.cuh 第 1330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1330)

<a id="args-aeb9ea92b5669f"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ == 900)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：原 tensor为 `sQ`，tile为 `Shape<_64`，tile 坐标为 `_64>{}`，模式投影为 `Coord<_0`，`_8>{}`。 [splitkv_mla.cuh 第 1103 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1103)

<a id="args-b0642ccb43f69a"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_`：原 tensor为 `g_sequence`，tile为 `tile_shape`，tile 坐标为 `make_coord(_)`。 [utils.cuh 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L84)

<a id="args-811fe3d4b80b6f"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_`：原 tensor为 `g_sequence`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _0{})`。 [utils.cuh 第 73 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L73)

<a id="args-af68a311f62ff8"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_`：原 tensor为 `m_tensor(_, _, head_idx)`，tile为 `cute::make_shape(1, get<1>(tile_shape))`，tile 坐标为 `make_coord(offset, _0{})`。 [utils.cuh 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L68)

<a id="args-702362f39573e9"></a> `ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_`：原 tensor为 `m_tensor(head_idx, _)`，tile为 `cute::make_shape(_1{})`，tile 坐标为 `make_coord(offset)`。 [utils.cuh 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L80)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
