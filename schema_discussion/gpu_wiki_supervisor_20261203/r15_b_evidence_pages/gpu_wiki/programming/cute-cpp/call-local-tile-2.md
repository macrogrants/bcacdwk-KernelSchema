# local_tile · 调用时的参数与作用域（2）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6b5cb579546122"></a> `Arguments`：原 tensor为 `C`，tile为 `make_tile(Int<kCTAM>{}, Int<kCTAN>{})`，tile 坐标为 `make_coord(tile_id_m, tile_id_n)`。 [naive_ws_hgemm_sm8x.cu 第 400 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L400)

<a id="args-8f4e3ef7b360b1"></a> `Callbacks`：原 tensor为 `cRow`，tile为 `typename ThreadMap::CtaShapeMNL{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [visitor_store.hpp 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L628)

<a id="args-c01dd0cc6905f7"></a> `Callbacks`：原 tensor为 `mRow`，tile为 `typename ThreadMap::CtaShapeMNL{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [visitor_store.hpp 第 618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L618)

<a id="args-2ebdcaeb2d713f"></a> `CheckpointingSsuStorage`：原 tensor为 `smem_A_full`，tile为 `make_shape(Int<D_PER_CTA>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(_0{}, _0{})`。 [kernel_checkpointing_ssu.cuh 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L324)

<a id="args-028aa37e2ffb46"></a> `CheckpointingSsuStorage`：原 tensor为 `smem_B_full`，tile为 `make_tile(Int<N_PER_PASS>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(n, _0{})`。 [kernel_checkpointing_ssu.cuh 第 431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L431)

<a id="args-f665a31c07744d"></a> `CheckpointingSsuStorage`：原 tensor为 `smem_CB_full`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(_0{}, NPREDICTED_PAD_MMA_M / MAX_WINDOW_PAD_MMA_K)`。 [kernel_checkpointing_ssu.cuh 第 769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L769)

<a id="args-4796fa74944d97"></a> `CheckpointingSsuStorage8bit`：原 tensor为 `smem_A_full`，tile为 `make_shape(Int<D_PER_CTA>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(_0{}, _0{})`。 [kernel_checkpointing_ssu_8bit.cuh 第 330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L330)

<a id="args-7c3d982ca5bcad"></a> `CheckpointingSsuStorage8bit`：原 tensor为 `smem_B_full`，tile为 `make_tile(Int<N_PER_PASS>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(n, _0{})`。 [kernel_checkpointing_ssu_8bit.cuh 第 431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L431)

<a id="args-2f1a76c5696b9b"></a> `CheckpointingSsuStorage8bit`：原 tensor为 `smem_C`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<K_TILE>{})`，tile 坐标为 `make_coord(_0{}, _)`。 [kernel_checkpointing_ssu_8bit.cuh 第 970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L970)

<a id="args-7e1eec99cb3ac7"></a> `CheckpointingSsuStorage8bit`：原 tensor为 `smem_C`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<MMA_prop::K_BIG>{})`，tile 坐标为 `make_coord(_0{}, kpair)`。 [kernel_checkpointing_ssu_8bit.cuh 第 470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L470)

<a id="args-465c0cf98b3593"></a> `CheckpointingSsuStorage8bit`：原 tensor为 `smem_CB_full`，tile为 `make_tile(Int<NPREDICTED_PAD_MMA_M>{}, Int<MAX_WINDOW_PAD_MMA_K>{})`，tile 坐标为 `make_coord(_0{}, NPREDICTED_PAD_MMA_M / MAX_WINDOW_PAD_MMA_K)`。 [kernel_checkpointing_ssu_8bit.cuh 第 1126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1126)

<a id="args-4e5a7ae935d459"></a> `CheckpointingSsuStorage8bit`：原 tensor为 `smem_x_trans`，tile为 `make_shape(Int<D_PER_CTA>{}, Int<NPREDICTED_PAD_MMA_M>{})`，tile 坐标为 `make_coord(_0{}, _0{})`。 [kernel_checkpointing_ssu_8bit.cuh 第 776 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L776)

<a id="args-8a74ee130f089b"></a> `CollectiveLoadTma`：原 tensor为 `mK_full`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [fmha_collective_load.hpp 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L72)

<a id="args-8aff4209db3f63"></a> `CollectiveLoadTma`：原 tensor为 `mQ_full`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [fmha_collective_load.hpp 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L77)

<a id="args-ca5e35f5bdad5f"></a> `CollectiveLoadTma`：原 tensor为 `mV_full`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [fmha_collective_load.hpp 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L82)

<a id="args-ff7f666281d28a"></a> `CollectiveLoadTma`：原 tensor为 `m_full`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`X>{}`。 [fmha_collective_load.hpp 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L97)

<a id="args-b2d48b69a0c14d"></a> `CollectiveLoadTma`：原 tensor为 `m_full`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [fmha_collective_load.hpp 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L92)

<a id="args-4a5e8c6a3d67b2"></a> `CollectiveLoadTma`：原 tensor为 `m_full`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [fmha_collective_load.hpp 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L87)

<a id="args-cf55c9c565ee2e"></a> `CollectiveLoadTma`：原 tensor为 `m_offset`，tile为 `make_tile(BlkSeqQ, HeadSize)`，tile 坐标为 `make_coord(_, _0{})`。 [load_tma.hpp 第 105 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_tma.hpp#L105)

<a id="args-8e2e4333c0f027"></a> `CollectiveLoadTma`：原 tensor为 `m_offset`，tile为 `make_tile(HeadSize, BlkSeqKV)`，tile 坐标为 `make_coord(_0{}, _)`。 [load_tma.hpp 第 147 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_tma.hpp#L147)

<a id="args-303255ec2cc469"></a> `ConsumerStoreCallbacks`：原 tensor为 `mAux`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,Int<0>{})`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 739 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L739)

<a id="args-49d28fc435111d"></a> `ConsumerStoreCallbacks`：原 tensor为 `mAux`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 292 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L292)

<a id="args-615dd4b7eee505"></a> `ConsumerStoreCallbacks`：原 tensor为 `mAux`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `tile_coord_mnl`。 [sm90_visitor_allreduce_tma_warpspecialized.hpp 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L269)

<a id="args-269647ecf8d4a5"></a> `ConsumerStoreCallbacks`：原 tensor为 `mBuf`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(_,n,_)`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1633 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1633)

<a id="args-caba3f71e265b5"></a> `ConsumerStoreCallbacks`：原 tensor为 `mBuf`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,_,_)`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 2105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L2105)

<a id="args-2aa936bd0888a8"></a> `ConsumerStoreCallbacks`：原 tensor为 `mCol`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,_)`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 2095 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L2095)

<a id="args-60f2910515d348"></a> `ConsumerStoreCallbacks`：原 tensor为 `mIdx`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,Int<0>{})`。 [sm90_visitor_scatter.hpp 第 274 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L274)

<a id="args-5a69038837d060"></a> `ConsumerStoreCallbacks`：原 tensor为 `mOut`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,Int<0>{})`。 [sm90_visitor_scatter.hpp 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L270)

<a id="args-19c76712785819"></a> `ConsumerStoreCallbacks`：原 tensor为 `mRow`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,_)`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1618)

<a id="args-2b18feb8f3b01a"></a> `ConsumerStoreCallbacks`：原 tensor为 `mRow(_,_,l)`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m, n)`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1585 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1585)

<a id="args-187cd4d9714374"></a> `ConsumerStoreCallbacks`：原 tensor为 `mSFD`，tile为 `args.epi_tile`，tile 坐标为 `make_coord(_, _,l)`。 [sm120_visitor_store_tma_warpspecialized.hpp 第 477 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L477)

<a id="args-28aa90870d9811"></a> `ConsumerStoreCallbacks`：原 tensor为 `mSFD`，tile为 `args.epi_tile`，tile 坐标为 `make_coord(_,_,tile_coord_l)`。 [sm100_visitor_store_tma_warpspecialized.hpp 第 301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L301)

<a id="args-170d046a24a18b"></a> `DstEngine`：原 tensor为 `Tensor    && tensor`，tile为 `Tiler const& tiler`，tile 坐标为 `Coord const& coord`。 [tensor_impl.hpp 第 1037 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1037)

<a id="args-b49c1e17b25d0a"></a> `DstEngine`：原 tensor为 `Tensor    && tensor`，tile为 `Tiler const& tiler`，tile 坐标为 `Coord const& coord`，模式投影为 `Proj  const& proj`。 [tensor_impl.hpp 第 1061 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1061)

<a id="args-22bdec91bceb75"></a> `DstEngine`：原 tensor为 `static_cast<Tensor&&>(tensor)`，tile为 `dice(proj, tiler)`，tile 坐标为 `dice(proj, coord)`。 [tensor_impl.hpp 第 1066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L1066)

<a id="args-1b61d361cb74cd"></a> `DstEngine`：原 tensor为 `std::forward<Tensor>(tensor)`，tile为 `dice(proj, tiler)`，tile 坐标为 `dice(proj, coord)`。 [tensor.hpp 第 931 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L931)

<a id="args-3f879921c99f92"></a> `DstTensor`：原 tensor为 `mK(_, _, get<2>(blk_coord_cache))`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _0{})`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L199)

<a id="args-d36d61b2420c34"></a> `DstTensor`：原 tensor为 `mV(_, _, get<2>(blk_coord_cache))`，tile为 `TileShapePV{}`，tile 坐标为 `make_coord(_, _0{}, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L226)

<a id="args-4de6b6cbaaa009"></a> `FrgLayout`：原 tensor为 `mBias_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [epilogue_moe_finalize.hpp 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L254)

<a id="args-df4aaf0d9aff10"></a> `FrgLayout`：原 tensor为 `mC_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [epilogue_moe_finalize.hpp 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L243)

<a id="args-c69b57343b4787"></a> `FrgLayout`：原 tensor为 `mD_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [epilogue_moe_finalize.hpp 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L245)

<a id="args-5678390b3fa159"></a> `FrgLayout`：原 tensor为 `mScale_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [epilogue_moe_finalize.hpp 第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L256)

<a id="args-9e73c9a618ca60"></a> `Fused_Moe_Kernel_routine_sm80`：原 tensor为 `mBias_gate_mn`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cute::make_coord(cute::_, cute::_, cute::_)`，模式投影为 `cute::Step<cute::_1`，`cute::_1`，`X>{}`。 [fused_moe_kernel_routine.cuh 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L108)

<a id="args-c2d7a59778b613"></a> `Fused_Moe_Kernel_routine_sm80`：原 tensor为 `mBias_mn`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cute::make_coord(cute::_, cute::_, cute::_)`，模式投影为 `cute::Step<cute::_1`，`cute::_1`，`X>{}`。 [fused_moe_kernel_routine.cuh 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L104)

<a id="args-4fd1bf8b85ac95"></a> `Fused_Moe_Kernel_routine_sm80`：原 tensor为 `mInput_mk`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cute::make_coord(cute::_, cute::_, cute::_)`，模式投影为 `cute::Step<cute::_1`，`X`，`cute::_1>{}`。 [fused_moe_kernel_routine.cuh 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L94)

<a id="args-732f9f73dd5fb7"></a> `Fused_Moe_Kernel_routine_sm80`：原 tensor为 `mOutput_mn`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cute::make_coord(cute::_, cute::_, cute::_)`，模式投影为 `cute::Step<cute::_1`，`cute::_1`，`X>{}`。 [fused_moe_kernel_routine.cuh 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L112)

<a id="args-31ef4d39b3820b"></a> `Fused_Moe_Kernel_routine_sm80`：原 tensor为 `mfc1_gate_nk`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cute::make_coord(cute::_, cute::_, cute::_)`，模式投影为 `cute::Step<X`，`cute::_1`，`cute::_1>{}`。 [fused_moe_kernel_routine.cuh 第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L97)

<a id="args-39a55eb60c2034"></a> `Fused_Moe_Kernel_routine_sm80`：原 tensor为 `mfc1_nk`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cute::make_coord(cute::_, cute::_, cute::_)`，模式投影为 `cute::Step<X`，`cute::_1`，`cute::_1>{}`。 [fused_moe_kernel_routine.cuh 第 100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L100)

<a id="args-d81b9b09f95da4"></a> `FusionTensorMaps`：原 tensor为 `mC`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `coord_shape`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 522 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L522)

<a id="args-a5d37d9b4d6788"></a> `FusionTensorMaps`：原 tensor为 `mD`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `coord_shape`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L702)

<a id="args-359297e04d59b6"></a> `FusionTensorMaps`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `make_coord(m_coord, n_coord)`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 780 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L780)

<a id="args-7b59356352eccc"></a> `Gather`：原 tensor为 `gmem_tensor_coord`，tile为 `TileShapeAcc{}`，tile 坐标为 `take<0`，模式投影为 `3>(cta_coord)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 2065 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2065)

<a id="args-66263d4bbcf084"></a> `Gather`：原 tensor为 `mCL`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 945 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L945)

<a id="args-4e52e1a6f23918"></a> `Gather`：原 tensor为 `mCL`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1025 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1025)

<a id="args-c63fdda3361b5e"></a> `Gather`：原 tensor为 `mCLT`，tile为 `TileShapePV{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 947 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L947)

<a id="args-f9400ad39eb232"></a> `Gather`：原 tensor为 `mCLT`，tile为 `TileShapePV{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1027 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1027)

<a id="args-8fcda8ec832f50"></a> `Gather`：原 tensor为 `mKR`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 946 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L946)

<a id="args-9e3feecb9210c9"></a> `Gather`：原 tensor为 `mKR`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1026 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1026)

<a id="args-830558e3619ba9"></a> `Gather`：原 tensor为 `mLSE`，tile为 `append<3>(cta_tiler_pv, _1{})`，tile 坐标为 `take<0`，模式投影为 `3>(cta_coord)`，`Step<_1`，`Underscore`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1880 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1880)

<a id="args-60ddb911403d32"></a> `Gather`：原 tensor为 `mLSE_buff`，tile为 `append<3>(cta_tiler_pv, _1{})`，tile 坐标为 `take<0`，模式投影为 `3>(cta_coord)`，`Step<_1`，`Underscore`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1976 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1976)

<a id="args-eaca5bd3679841"></a> `Gather`：原 tensor为 `mLSE_max_buff`，tile为 `append<3>(cta_tiler_pv, _1{})`，tile 坐标为 `take<0`，模式投影为 `3>(cta_coord)`，`Step<_1`，`Underscore`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1964 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1964)

<a id="args-0b7a599c70d810"></a> `Gather`：原 tensor为 `mO`，tile为 `TileShapeAcc{}`，tile 坐标为 `take<0`，模式投影为 `3>(cta_coord)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 2040 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2040)

<a id="args-4d80a7a63d3711"></a> `Gather`：原 tensor为 `mO`，tile为 `cta_tiler_pv`，tile 坐标为 `take<0`，模式投影为 `3>(cta_coord)`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1849 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1849)

<a id="args-a2e2f882fd96f7"></a> `Gather`：原 tensor为 `mQL`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 849 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L849)

<a id="args-20159ccf20f77e"></a> `Gather`：原 tensor为 `mQL`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 929 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L929)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
