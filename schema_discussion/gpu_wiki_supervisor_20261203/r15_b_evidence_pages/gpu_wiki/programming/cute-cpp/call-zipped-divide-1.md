# zipped_divide · 调用时的参数与作用域（1）

将 tile 内坐标与余下 tile 坐标分组为两个 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7b3da296222d7d"></a> 原布局或 tensor为 `mOutput`，tiler为 `typename AmpereUnpredicatedFprop::TilerOut{}`。 [ampere_gather_scatter_conv.cu 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L140)

<a id="args-714ad42bf4dc44"></a> 原布局或 tensor为 `mOutputScatter`，tiler为 `typename AmpereUnpredicatedFprop::TilerOut{}`。 [ampere_gather_scatter_conv.cu 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_gather_scatter_conv.cu#L248)

<a id="args-8cfc4b937c320d"></a> `A`：原布局或 tensor为 `ComposedLayout<A`，tiler为 `O`，`B> const& a`，`Tiler                 const& b`。 [layout_composed.hpp 第 475 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L475)

<a id="args-2f802190d6ca27"></a> `A`：原布局或 tensor为 `a.layout_b()`，tiler为 `b`。 [layout_composed.hpp 第 478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L478)

<a id="args-b2719691e61192"></a> `AccEngine`：原布局或 tensor为 `coalesce(tTR_cCD)`，tiler为 `mclC.compose(Int<VC>{})`。 [sm100_epilogue_nosmem.hpp 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L287)

<a id="args-cb58867431e6c2"></a> `AccEngine`：原布局或 tensor为 `coalesce(tTR_cCD)`，tiler为 `mclD.compose(Int<VD>{})`。 [sm100_epilogue_nosmem.hpp 第 276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L276)

<a id="args-ef0801512fbe26"></a> `AccEngine`：原布局或 tensor为 `coalesce(tTR_cCD_mn)`，tiler为 `mclC.compose(Int<VC>{})`。 [sm100_epilogue_nosmem.hpp 第 695 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L695)

<a id="args-69c975e66899b3"></a> `AccEngine`：原布局或 tensor为 `coalesce(tTR_cCD_mn)`，tiler为 `mclD.compose(Int<VD>{})`。 [sm100_epilogue_nosmem.hpp 第 735 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L735)

<a id="args-e7766712b5c281"></a> `AccEngine`：原布局或 tensor为 `coalesce(tTR_pCD_mn)`，tiler为 `mclC.compose(Int<VC>{})`。 [sm100_epilogue_nosmem.hpp 第 731 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L731)

<a id="args-8a4df7bed7d5c3"></a> `AccEngine`：原布局或 tensor为 `coalesce(tTR_pCD_mn)`，tiler为 `mclD.compose(Int<VD>{})`。 [sm100_epilogue_nosmem.hpp 第 781 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L781)

<a id="args-430f5b4ff0524e"></a> `Alpha`：原布局或 tensor为 `tCgC`，tiler为 `epi_tiler_v`。 [05_mma_tma_epi_sm100.cu 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L397)

<a id="args-6402c093b06bce"></a> `Alpha`：原布局或 tensor为 `tCgD`，tiler为 `epi_tiler_v`。 [05_mma_tma_epi_sm100.cu 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L398)

<a id="args-1b1bc43eab5a6d"></a> `Alpha`：原布局或 tensor为 `tCtAcc`，tiler为 `epi_tiler_v`。 [05_mma_tma_epi_sm100.cu 第 396 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L396)

<a id="args-a3c77c320c8853"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `coalesce(tC_cAux(_,_,_,epi_m,epi_n))`，tiler为 `MCL.compose(Int<V>{})`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 557 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L557)

<a id="args-b75560e20c2103"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `coalesce(tC_cAux_mn)`，tiler为 `MCL.compose(Int<V>{})`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 555 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L555)

<a id="args-86c7afbabc0ace"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `make_layout(take<0,2>(CtaTileShapeMNK{}))`，tiler为 `EpilogueTile{}`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1348)

<a id="args-e913371c759b2c"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `make_layout(take<0,2>(args.tile_shape_mnk))`，tiler为 `args.epi_tile`。 [sm100_visitor_store_tma_warpspecialized.hpp 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L298)

<a id="args-742be07312d1ce"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `tC_cAux`，tiler为 `MCL.compose(Int<V>{})`。 [sm90_visitor_compute_tma_warpspecialized.hpp 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L562)

<a id="args-62d7a7bb32bc07"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `tCcCol_flt`，tiler为 `MCL.compose(Int<V>{})`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1762 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1762)

<a id="args-ed0d230b5a0907"></a> `CopyAtom`：原布局或 tensor为 `mA`，tiler为 `cta_tiler`。 [tma_mcast_load_testbed.hpp 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L81)

<a id="args-8df6b6f4af00e5"></a> `CopyAtom`：原布局或 tensor为 `mB`，tiler为 `cta_tiler`。 [tma_mcast_load_testbed.hpp 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L82)

<a id="args-93284378714d37"></a> `DstEngine`：原布局或 tensor为 `Tensor    && tensor`，tiler为 `Tiler const& tiler`。 [tensor_impl.hpp 第 937 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L937)

<a id="args-089b12d6dba647"></a> `DstEngine`：原布局或 tensor为 `dst`，tiler为 `dst_null`。 [copy.hpp 第 295 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L295)

<a id="args-8bfe944f3d1424"></a> `DstEngine`：原布局或 tensor为 `dst_v`，tiler为 `make_tile(shape<0>(dst_v), dst_null)`。 [copy.hpp 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L208)

<a id="args-1972bf0da3796b"></a> `DstEngine`：原布局或 tensor为 `src`，tiler为 `dst_null`。 [copy.hpp 第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L296)

<a id="args-20a488e5fcf2d9"></a> `DstEngine`：原布局或 tensor为 `src_v`，tiler为 `make_tile(shape<0>(src_v), dst_null)`。 [copy.hpp 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L209)

<a id="args-1ecc832d940de7"></a> `DstEngine`：原布局或 tensor为 `static_cast<Tensor&&>(tensor)`，tiler为 `tiler`。 [tensor_impl.hpp 第 988 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L988)

<a id="args-dddeefe8239f12"></a> `DstEngine`：原布局或 tensor为 `std::forward<Tensor>(tensor)`，tiler为 `tiler`。 [tensor.hpp 第 853 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L853)

<a id="args-03f9b9bec51b21"></a> `DstEngine`：原布局或 tensor为 `tensor.layout()`，tiler为 `tiler`。 [tensor_impl.hpp 第 941 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L941)

<a id="args-7c586a60277df8"></a> `ETensor`：原布局或 tensor为 `t_tensor`，tiler为 `e_tile`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 684 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L684)

<a id="args-144c9e4bab82b2"></a> `ETensor`：原布局或 tensor为 `tv_tensor`，tiler为 `thr_tile`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 694 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L694)

<a id="args-db15daa6961782"></a> `KTileIterator`：原布局或 tensor为 `tCcE`，tiler为 `vec`。 [sm120_sparse_mma_tma.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L702)

<a id="args-0b42301e248674"></a> `KTileIterator`：原布局或 tensor为 `tCgE`，tiler为 `vec`。 [sm120_sparse_mma_tma.hpp 第 704 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L704)

<a id="args-5e06e466ad9c97"></a> `LayoutOut`：原布局或 tensor为 `dst`，tiler为 `Int<NumValPerSrcReg>{}`。 [mixed_input_utils.hpp 第 855 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L855)

<a id="args-ee6aeb2d00187c"></a> `LayoutOut`：原布局或 tensor为 `dst`，tiler为 `pack`。 [mixed_input_utils.hpp 第 1022 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1022)

<a id="args-b2dbfa66606b45"></a> `LayoutOut`：原布局或 tensor为 `scales`，tiler为 `Int<NumValPerSrcReg>{}`。 [mixed_input_utils.hpp 第 924 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L924)

<a id="args-ac1fc0b0b8f858"></a> `LayoutOut`：原布局或 tensor为 `scales`，tiler为 `pack`。 [mixed_input_utils.hpp 第 1038 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1038)

<a id="args-2db74d868c6baf"></a> `LayoutOut`：原布局或 tensor为 `scales_neg`，tiler为 `Int<NumValPerSrcReg>{}`。 [mixed_input_utils.hpp 第 878 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L878)

<a id="args-a50f0f8691a27f"></a> `LayoutOut`：原布局或 tensor为 `scales_pos`，tiler为 `Int<NumValPerSrcReg>{}`。 [mixed_input_utils.hpp 第 879 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L879)

<a id="args-b7f3d5f2a96e97"></a> `LayoutOut`：原布局或 tensor为 `src`，tiler为 `Int<NumValPerSrcReg>{}`。 [mixed_input_utils.hpp 第 854 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L854)

<a id="args-26c248851bb357"></a> `LayoutOut`：原布局或 tensor为 `zeros`，tiler为 `Int<NumValPerSrcReg>{}`。 [mixed_input_utils.hpp 第 956 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L956)

<a id="args-208becd1cd2efd"></a> `LayoutOut`：原布局或 tensor为 `zeros`，tiler为 `pack`。 [mixed_input_utils.hpp 第 1069 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1069)

<a id="args-c50984d0560409"></a> `MMA_Traits`：原布局或 tensor为 `t_tensor`，tiler为 `a_tile`。 [cute_extension.h 第 412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L412)

<a id="args-8e9db91b5ad2dc"></a> `MMA_Traits`：原布局或 tensor为 `tv_tensor`，tiler为 `thr_tile`。 [cute_extension.h 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L418)

<a id="args-4be21ec9291df9"></a> `Params`：原布局或 tensor为 `make_layout(take<0,2>(cta_tile_mnk))`，tiler为 `EpilogueTile{}`。 [sm100_epilogue_tma_warpspecialized.hpp 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L415)

<a id="args-a7d255a840838b"></a> `Params`：原布局或 tensor为 `make_layout(take<0,2>(tile_shape_MNK))`，tiler为 `EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L387)

<a id="args-8f32578ab6239c"></a> `Params`：原布局或 tensor为 `t_tensor`，tiler为 `a_tile`。 [sm120_blockscaled_mma_tma.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L451)

<a id="args-286256051ff87a"></a> `Params`：原布局或 tensor为 `t_tensor`，tiler为 `e_tile`。 [sm120_sparse_mma_tma.hpp 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L410)

<a id="args-9ae71351299e23"></a> `Params`：原布局或 tensor为 `tv_tensor`，tiler为 `thr_tile`。 [sm120_sparse_mma_tma.hpp 第 419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L419)

<a id="args-f4bf6b3415d51f"></a> `Result`：原布局或 tensor为 `cute::make_layout(gemm_problem_shape)`，tiler为 `TileShape_{}`。 [67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu 第 586 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L586)

<a id="args-9ccc76a59f93b9"></a> `Result`：原布局或 tensor为 `cute::make_layout(gemm_problem_shape)`，tiler为 `TileShape{}`。 [67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu 第 347 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L347)

<a id="args-bc9a303cfdee88"></a> `Result`：原布局或 tensor为 `cute::make_layout(problem)`，tiler为 `TileShape{}`。 [68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu 第 375 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L375)

<a id="args-25913e2d89d1e8"></a> `Sm120BlockScaledSFConfig`：原布局或 tensor为 `tiled_sfa`，tiler为 `atom_tile`。 [builder.cuh 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L170)

<a id="args-a4ec53b567f876"></a> `Sm120BlockScaledSFConfig`：原布局或 tensor为 `tiled_sfb`，tiler为 `atom_tile`。 [builder.cuh 第 220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L220)

<a id="args-72de4685786d20"></a> `Sm120BlockScaledSFConfig`：原布局或 tensor为 `tv_atom_sfa`，tiler为 `thr_tile`。 [builder.cuh 第 177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L177)

<a id="args-da99b2ed4b167f"></a> `Sm120BlockScaledSFConfig`：原布局或 tensor为 `tv_atom_sfb`，tiler为 `thr_tile`。 [builder.cuh 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L227)

<a id="args-c7cb2f587f9215"></a> `StructuredSparseCompressorUtility`：原布局或 tensor为 `gA`，tiler为 `cute::Shape<_1`，`cute::Int<ChunkSize>>{}`。 [sparse_gemm_compressor.hpp 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L204)

<a id="args-5b233592bd77fb"></a> `TV_Tiler`：原布局或 tensor为 `tensor`，tiler为 `Tiler_MN{}`。 [partitioner.hpp 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/partitioner.hpp#L74)

<a id="args-7c5fcbb9011dc7"></a> `TensorStorage`：原布局或 tensor为 `col_layout`，tiler为 `tile_mn`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 1105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L1105)

<a id="args-15fc44de24dbc0"></a> `TensorStorage`：原布局或 tensor为 `row_layout`，tiler为 `tile_mn`。 [sm90_ssd_epilogue.hpp 第 456 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L456)

<a id="args-d34acf32a11e95"></a> `TensorTransposedSmemB`：原布局或 tensor为 `gmma_sB(_,_,read_stage)`，tiler为 `WarpTileShape`。 [sm90_wgmma_transpose.hpp 第 367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L367)

<a id="args-53c1a38eb635f3"></a> `TensorTransposedSmemB`：原布局或 tensor为 `sB(_,_,read_stage)`，tiler为 `WarpTileShape`。 [sm90_wgmma_transpose.hpp 第 366 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L366)

<a id="args-ef991497fd855e"></a> `TensorTransposedSmemB`：原布局或 tensor为 `tCsB`，tiler为 `CopyTileShape`。 [sm90_wgmma_transpose.hpp 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L218)

<a id="args-f63917f5e5b323"></a> `TensorTransposedSmemB`：原布局或 tensor为 `tCsB_transposed`，tiler为 `CopyTileShape`。 [sm90_wgmma_transpose.hpp 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L219)

<a id="args-250f626a0cc82f"></a> `TileShape`：原布局或 tensor为 `cute::make_layout(problem)`，tiler为 `TileShape{}`。 [hopper_fp8_commandline.hpp 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/hopper_fp8_commandline.hpp#L202)

[返回zipped_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
