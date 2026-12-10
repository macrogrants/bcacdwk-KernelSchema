# local_tile · 调用时的参数与作用域（3）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e40e91c43127d7"></a> `Gather`：原 tensor为 `mQR`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 850 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L850)

<a id="args-2c980088e10cd9"></a> `Gather`：原 tensor为 `mQR`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 930 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L930)

<a id="args-5340029b4d62f2"></a> `KLoader`：原 tensor为 `mDS(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `1>(TileShape_MNK{})`，模式投影为 `make_coord(_0{}, _)`。 [load_k.cuh 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L98)

<a id="args-542901f9496aa0"></a> `KLoader`：原 tensor为 `mDS(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `1>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _)`。 [load_k.cuh 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L95)

<a id="args-2fea51d209ed72"></a> `KLoader`：原 tensor为 `mK(_, _, bidh, bidb)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [load_k.cuh 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L89)

<a id="args-1b8b74b45f42d1"></a> `KLoader`：原 tensor为 `mSFK(_, _, bidh, bidb)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [load_k.cuh 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L91)

<a id="args-47d0d4427845c1"></a> `KTileIterator`：原 tensor为 `cSFA_mkl`，tile为 `make_tile(Int<ScaleMsPerTile>{})`，tile 坐标为 `make_coord(m_coord,_,l_coord)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L446)

<a id="args-d26de38d69eb07"></a> `KTileIterator`：原 tensor为 `cSFB_nkl`，tile为 `make_tile(Int<ScaleNsPerTile>{})`，tile 坐标为 `make_coord(n_coord,_,l_coord)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L452)

<a id="args-94783cb4496861"></a> `KTileIterator`：原 tensor为 `cScaleA_mkl`，tile为 `make_tile(Int<ScaleMsPerTile>{})`，tile 坐标为 `make_coord(m_coord,_,l_coord)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 407 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L407)

<a id="args-f3355ca8aac63f"></a> `KTileIterator`：原 tensor为 `cScaleB_nkl`，tile为 `make_tile(Int<ScaleNsPerTile>{})`，tile 坐标为 `make_coord(n_coord,_,l_coord)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 413 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L413)

<a id="args-3a812c49d9d98d"></a> `KTileIterator`：原 tensor为 `gE`，tile为 `select<0`，tile 坐标为 `2>(TileShape{})`，模式投影为 `blk_coord`。 [sm120_sparse_mma_tma.hpp 第 643 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L643)

<a id="args-2dc80ca11991c4"></a> `KTileIterator`：原 tensor为 `iSFA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 637 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L637)

<a id="args-a1d9ae1e5f673d"></a> `KTileIterator`：原 tensor为 `iSFB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 639 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L639)

<a id="args-bf23f5e708a67d"></a> `KTileIterator`：原 tensor为 `mA_mk`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_implicit_gemm_umma_warpspecialized.hpp 第 785 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L785)

<a id="args-53850085637fa9"></a> `KTileIterator`：原 tensor为 `mB_nk`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_implicit_gemm_umma_warpspecialized.hpp 第 786 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L786)

<a id="args-a1f12dc3cf0163"></a> `KTileIterator`：原 tensor为 `mSFA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 636 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L636)

<a id="args-477b912e1bbb8d"></a> `KTileIterator`：原 tensor为 `mSFA_mkl`，tile为 `make_tile(Int<ScaleMsPerTile>{})`，tile 坐标为 `make_coord(m_coord,_,l_coord)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 443 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L443)

<a id="args-e3d8d999165337"></a> `KTileIterator`：原 tensor为 `mSFA_mkl`，tile为 `make_tile(Int<ScaleMsPerTile>{}, Int<1>{})`，tile 坐标为 `make_coord(m_coord,_,l_coord)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 516 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L516)

<a id="args-d9be1e8bbda399"></a> `KTileIterator`：原 tensor为 `mSFB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 638 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L638)

<a id="args-5021e1ab2ea556"></a> `KTileIterator`：原 tensor为 `mSFB_nkl`，tile为 `make_tile(Int<ScaleNsPerTile>{})`，tile 坐标为 `make_coord(n_coord,_,l_coord)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L449)

<a id="args-2e5156738ddcd6"></a> `KTileIterator`：原 tensor为 `mSFB_nkl`，tile为 `make_tile(Int<ScaleNsPerTile>{}, Int<1>{})`，tile 坐标为 `make_coord(n_coord,_,l_coord)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 519 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L519)

<a id="args-951cc39601ff50"></a> `KTileIterator`：原 tensor为 `mS_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_mixed_input.hpp 第 933 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L933)

<a id="args-38262a5863c63a"></a> `KTileIterator`：原 tensor为 `mScaleA_mkl`，tile为 `make_tile(Int<ScaleMsPerTile>{})`，tile 坐标为 `make_coord(m_coord,_,l_coord)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 404 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L404)

<a id="args-8a4e6b438b06aa"></a> `KTileIterator`：原 tensor为 `mScaleB_nkl`，tile为 `make_tile(Int<ScaleNsPerTile>{})`，tile 坐标为 `make_coord(n_coord,_,l_coord)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 410 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L410)

<a id="args-004f30e7b6be40"></a> `KTileIterator`：原 tensor为 `make_identity_tensor(Shape_MK)`，tile为 `make_shape(get<0>(TileShape{}), get<2>(TileShape{}))`，tile 坐标为 `make_shape(m_coord, k_coord)`。 [sm120_sparse_mma_tma.hpp 第 695 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L695)

<a id="args-54d3f6d57ea041"></a> `LSEWriter`：原 tensor为 `mLSE(_, bidh, bidb)`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [lse_writer.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L92)

<a id="args-f683661d75e847"></a> `LSEWriter`：原 tensor为 `mLSE(_, bidh, bidb)`，tile为 `cute::Shape<cute::Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [lse_writer.cuh 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L49)

<a id="args-f28e8076ab3085"></a> `MainloopParams`：原 tensor为 `SFA_mkl_ident`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 730 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L730)

<a id="args-6b722b39167346"></a> `MainloopParams`：原 tensor为 `SFB_nkl_ident`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 732 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L732)

<a id="args-11467cff1eadf4"></a> `MainloopParams`：原 tensor为 `mA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 656 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L656)

<a id="args-e0376b8ef2ea65"></a> `MainloopParams`：原 tensor为 `mB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 657 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L657)

<a id="args-d1bb82b2607bdb"></a> `MainloopParams`：原 tensor为 `mSFA_mkl`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 725 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L725)

<a id="args-c1b380bd971c36"></a> `MainloopParams`：原 tensor为 `mSFB_nkl`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 727 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L727)

<a id="args-8df67a3fddc923"></a> `MainloopStorage`：原 tensor为 `mY_mn`，tile为 `take<0`，tile 坐标为 `2>(TileShape{})`，模式投影为 `make_coord(_,_,_)`。 [sm100_ssd_epilogue.hpp 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L255)

<a id="args-db3ca2890fab07"></a> `MetadataOneChunk2to4`：原 tensor为 `gA`，tile为 `shape(cAsA_layout{})`，tile 坐标为 `cta_coord`。 [sm90_sparse_gemm_compressor.hpp 第 339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L339)

<a id="args-1478650e672f9f"></a> `MetadataOneChunk2to4`：原 tensor为 `gAC`，tile为 `shape(cACsAC_layout{})`，tile 坐标为 `cta_coord`。 [sm90_sparse_gemm_compressor.hpp 第 340 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L340)

<a id="args-e0fcd9a411e815"></a> `MetadataOneChunk2to4`：原 tensor为 `gE`，tile为 `shape(cEsE_layout{})`，tile 坐标为 `cta_coord`。 [sm90_sparse_gemm_compressor.hpp 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L341)

<a id="args-7641d978e1c979"></a> `NoOpRefill`：原 tensor为 `sQ_full`，tile为 `make_shape(Int<kBlockMPerWG>{}, Int<kBlockK>{})`，tile 坐标为 `make_coord(wg_id, 0)`。 [mainloop.cuh 第 536 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L536)

<a id="args-2eac826c04f9ee"></a> `OutputTileThreadLayout`：原 tensor为 `xT`，tile为 `CtaShapeMNL{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [visitor_2x.hpp 第 413 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L413)

<a id="args-61bd078169ca62"></a> `OutputWriter`：原 tensor为 `mO(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [output_writer.cuh 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L89)

<a id="args-4724b6d3e3e5ca"></a> `Params`：原 tensor为 `SFA_mkl_ident`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 700 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L700)

<a id="args-507f7ec3f30493"></a> `Params`：原 tensor为 `SFB_nkl_ident`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L702)

<a id="args-97840d37d02ab5"></a> `Params`：原 tensor为 `cA_mk`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_cpasync_warpspecialized.hpp 第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L328)

<a id="args-dec274d459380e"></a> `Params`：原 tensor为 `cB_nk`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_cpasync_warpspecialized.hpp 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L329)

<a id="args-7a4a1203b92364"></a> `Params`：原 tensor为 `coordD`，tile为 `take<0`，tile 坐标为 `2>(TileShape{})`，模式投影为 `make_coord(m, n, l)`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L245)

<a id="args-226cb356d97d65"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset), mLSE)`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [flash_bwd_preprocess_kernel.h 第 165 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L165)

<a id="args-5cafe7186b71d2"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset, _0{}), mO)`，tile为 `TileShape_MK{}`，tile 坐标为 `make_coord(m_block, _0{})`。 [flash_bwd_preprocess_kernel.h 第 159 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L159)

<a id="args-623e5432ddbc78"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset, _0{}), mdK)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(n_block, _0{})`。 [epilogue_bwd.hpp 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L232)

<a id="args-988f926921820d"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset, _0{}), mdO)`，tile为 `TileShape_MK{}`，tile 坐标为 `make_coord(m_block, _0{})`。 [flash_bwd_preprocess_kernel.h 第 161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L161)

<a id="args-ac5c5a6dab67ca"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset, _0{}), mdV)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(n_block, _0{})`。 [epilogue_bwd.hpp 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L234)

<a id="args-f511968e95fecf"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset_padded * kHeadDim), mdQaccum)`，tile为 `Shape<Int<kBlockM * kHeadDim>>{}`，tile 坐标为 `make_coord(m_block)`。 [flash_bwd_preprocess_kernel.h 第 233 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L233)

<a id="args-fc75d4749350e6"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset_padded), mLSElog2)`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [flash_bwd_preprocess_kernel.h 第 226 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L226)

<a id="args-027093d6b6314e"></a> `Params`：原 tensor为 `cute::domain_offset(make_coord(seqlen_info.offset_padded), mdPsum)`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [flash_bwd_preprocess_kernel.h 第 215 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L215)

<a id="args-2afcb6f1619579"></a> `Params`：原 tensor为 `domain_offset(make_coord(_0{}, seqlen_info.offset_k, _0{}), mVt_TMA)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK_PV{})`，模式投影为 `make_coord(_0{}, _, _)`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 663 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L663)

<a id="args-0d73ae19da48a4"></a> `Params`：原 tensor为 `domain_offset(make_coord(_0{}, seqlen_info.offset_k_new), mVnewt_TMA)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK_PV{})`，模式投影为 `make_coord(_0{}, _)`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1488 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1488)

<a id="args-22abe10f82ddf1"></a> `Params`：原 tensor为 `domain_offset(make_coord(offset_k, _0{}), mK)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm80.hpp 第 693 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L693)

<a id="args-21cae7cb09bd8a"></a> `Params`：原 tensor为 `domain_offset(make_coord(offset_k, _0{}), mV)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm80.hpp 第 694 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L694)

<a id="args-d343ca665b54d5"></a> `Params`：原 tensor为 `domain_offset(make_coord(offset_k, _0{}), mV)`，tile为 `select<2`，tile 坐标为 `1>(TileShape_MNK_PV{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1588 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1588)

<a id="args-5271266a4b5860"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset, _0{}), mdQ)`，tile为 `TileShape_MK{}`，tile 坐标为 `make_coord(m_block, _0{})`。 [flash_bwd_postprocess_kernel.h 第 231 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L231)

<a id="args-905f3f4d05773d"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_k, _0{}), mK)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(n_block, _0{})`。 [mainloop_bwd_sm80.hpp 第 434 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L434)

<a id="args-746c9ed0d313f1"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_k, _0{}), mV)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(n_block, _0{})`。 [mainloop_bwd_sm80.hpp 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L435)

<a id="args-4461d4942ad6e6"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_k, _0{}, _0{}), mK_TMA)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{}, _)`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 662 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L662)

<a id="args-11ad3390bbe88a"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_k_new, _0{}), mKnew)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm80.hpp 第 690 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L690)

<a id="args-73c2d830ceee1b"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_k_new, _0{}), mKnew_TMA)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1487 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1487)

<a id="args-b880b74cb1832a"></a> `Params`：原 tensor为 `domain_offset(make_coord(seqlen_info.offset_k_new, _0{}), mVnew)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm80.hpp 第 691 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L691)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
