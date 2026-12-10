# local_tile · 调用时的参数与作用域（5）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b7d03930581067"></a> `Params`：原 tensor为 `mQ_qdl`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L184)

<a id="args-36f6c745acdcd7"></a> `Params`：原 tensor为 `mSFA_mkl`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 695 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L695)

<a id="args-1b7af5a8f3051c"></a> `Params`：原 tensor为 `mSFA_mkl`，tile为 `MMA_SF_Tiler{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 700 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L700)

<a id="args-b8fd96ad84e5ba"></a> `Params`：原 tensor为 `mSFA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm120_blockscaled_mma_tma.hpp 第 593 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L593)

<a id="args-670a7afdf8711b"></a> `Params`：原 tensor为 `mSFB_nkl`，tile为 `CtaShape_MNK{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_array_warpspecialized_blockwise_scaling.hpp 第 697 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L697)

<a id="args-1c8f9ee0e86604"></a> `Params`：原 tensor为 `mSFB_nkl`，tile为 `MMA_SF_Tiler{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm103_blockscaled_mma_warpspecialized.hpp 第 701 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L701)

<a id="args-90de214a44a76b"></a> `Params`：原 tensor为 `mSFB_nkl`，tile为 `TileShapeSF{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 726 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L726)

<a id="args-9451fa361e203a"></a> `Params`：原 tensor为 `mSFB_nkl`，tile为 `TileShape_SF{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_blockscaled_mma_warpspecialized.hpp 第 744 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L744)

<a id="args-cc31e80f0549be"></a> `Params`：原 tensor为 `mSFB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm120_blockscaled_mma_tma.hpp 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L594)

<a id="args-f226a87e4b2b3e"></a> `Params`：原 tensor为 `mSFK(_, _, bidh, bidb)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop.cuh 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L407)

<a id="args-78fbcb755dc0f3"></a> `Params`：原 tensor为 `mSFQ(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [mainloop.cuh 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L404)

<a id="args-ec930ac52eaa02"></a> `Params`：原 tensor为 `mSFVt(_, _, bidh, bidb)`，tile为 `make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}))`，tile 坐标为 `make_coord(_0{}, _)`。 [mainloop.cuh 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L408)

<a id="args-ca856860f70b21"></a> `Params`：原 tensor为 `mS_mkl`，tile为 `ScaleTileShape{}`，tile 坐标为 `make_coord(_, _)`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L684)

<a id="args-f890a67508c36b"></a> `Params`：原 tensor为 `mS_mkl`，tile为 `ScaleTileShape{}`，tile 坐标为 `make_coord(_,_)`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 579 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L579)

<a id="args-da4e0329e5e745"></a> `Params`：原 tensor为 `mV`，tile为 `TileShapeDOV{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L474)

<a id="args-030219c93132c6"></a> `Params`：原 tensor为 `mV`，tile为 `TileShapeVDO{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 473 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L473)

<a id="args-a0dbe291dbc9c2"></a> `Params`：原 tensor为 `mV`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(_, _0{})`。 [mainloop_fwd_sm80.hpp 第 352 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L352)

<a id="args-a193d8d32af845"></a> `Params`：原 tensor为 `mV_dkl`，tile为 `TileShapePV{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_load_tma_warpspecialized.hpp 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L223)

<a id="args-93c3586b5a6ac7"></a> `Params`：原 tensor为 `mVt(_, _, bidh, bidb)`，tile为 `make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}))`，tile 坐标为 `make_coord(_0{}, _)`。 [mainloop.cuh 第 392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L392)

<a id="args-79a4f6a3900e12"></a> `Params`：原 tensor为 `mX_mkl`，tile为 `TileShapeIntraBMM2{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L273)

<a id="args-1732c410c17b77"></a> `Params`：原 tensor为 `mZ_mkl`，tile为 `ScaleTileShape{}`，tile 坐标为 `make_coord(_, _)`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L691)

<a id="args-52a5f01ab6b1cb"></a> `Params`：原 tensor为 `mZ_mkl`，tile为 `ScaleTileShape{}`，tile 坐标为 `make_coord(_,_)`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 585 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L585)

<a id="args-d0e5282c38a985"></a> `Params`：原 tensor为 `mZ_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [sm90_ssd_epilogue.hpp 第 271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L271)

<a id="args-12ea825b03bc54"></a> `Params`：原 tensor为 `m_offset`，tile为 `make_tile(HeadSize, BlkSeqQ)`，tile 坐标为 `make_coord(_0{}, _)`。 [store_tma.hpp 第 204 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L204)

<a id="args-4e9c3439ea0487"></a> `Params`：原 tensor为 `mdK(_, _, bidh, bidb)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(n_block, _0{})`。 [epilogue_bwd.hpp 第 204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L204)

<a id="args-3d4d7aa8871e1b"></a> `Params`：原 tensor为 `mdV(_, _, bidh, bidb)`，tile为 `select<1`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(n_block, _0{})`。 [epilogue_bwd.hpp 第 205 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L205)

<a id="args-35a8c9a991525b"></a> `ProducerLoadCallbacks`：原 tensor为 `mAlpha`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L256)

<a id="args-77320fc3346fe5"></a> `ProducerLoadCallbacks`：原 tensor为 `mAux`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `coord_shape`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L362)

<a id="args-9b0b48a57042be"></a> `ProducerLoadCallbacks`：原 tensor为 `mAux`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 274 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L274)

<a id="args-dd52ef050ad6ba"></a> `ProducerLoadCallbacks`：原 tensor为 `mBias`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L257)

<a id="args-452d1db227371a"></a> `ProducerLoadCallbacks`：原 tensor为 `mInvStddev`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L259)

<a id="args-7aa3a706b4ffb5"></a> `ProducerLoadCallbacks`：原 tensor为 `mMean`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L258)

<a id="args-66a698e85a9baf"></a> `ProducerLoadCallbacks`：原 tensor为 `mRow`，tile为 `take<0`，tile 坐标为 `2>(args.tile_shape_mnk)`，模式投影为 `make_coord(m,n,l)`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 612 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L612)

<a id="args-9df2a44f231682"></a> `QLoader`：原 tensor为 `mQ(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [load_q.cuh 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L78)

<a id="args-e326f93f19ce3b"></a> `QLoader`：原 tensor为 `mSFQ(_, _, bidh, bidb)`，tile为 `select<0`，tile 坐标为 `2>(TileShape_MNK{})`，模式投影为 `make_coord(m_block, _0{})`。 [load_q.cuh 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L79)

<a id="args-ef45c795f34d20"></a> `ResidueMNK`：原 tensor为 `mBias_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [sm70_epilogue_vectorized.hpp 第 313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L313)

<a id="args-d8912fe0d25303"></a> `ResidueMNK`：原 tensor为 `mC0_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [epilogue_tensor_broadcast.hpp 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L211)

<a id="args-9cd8de96675437"></a> `ResidueMNK`：原 tensor为 `mC1_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [epilogue_tensor_broadcast.hpp 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L212)

<a id="args-e609fd54e21bad"></a> `ResidueMNK`：原 tensor为 `mC_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [default_epilogue.hpp 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L192)

<a id="args-218673f4971ba5"></a> `ResidueMNK`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(blk_shape_MNK)`，模式投影为 `make_coord(m_coord, n_coord)`。 [default_epilogue.hpp 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L215)

<a id="args-0191fbc5677050"></a> `ResidueMNK`：原 tensor为 `mD_mnl`，tile为 `blk_shape_MNK`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [default_epilogue.hpp 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L193)

<a id="args-d4121f769f4134"></a> `Rotary`：原 tensor为 `mCos`，tile为 `Shape<Int<kBlockMN>`，tile 坐标为 `Int<kHeadDim / 2>>{}`，模式投影为 `make_coord(_, _0{})`。 [rotary.h 第 167 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L167)

<a id="args-4596add0e762b0"></a> `Rotary`：原 tensor为 `mSin`，tile为 `Shape<Int<kBlockMN>`，tile 坐标为 `Int<kHeadDim / 2>>{}`，模式投影为 `make_coord(_, _0{})`。 [rotary.h 第 168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L168)

<a id="args-8bfa2f96a9f324"></a> `SharedStorage`：原 tensor为 `coordC`，tile为 `make_shape(Int<CTA_M>{}, Int<CTA_N>{})`，tile 坐标为 `make_coord(work_tile_info.M_idx, work_tile_info.N_idx, work_tile_info.L_idx)`。 [tgv_gemm.cuh 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L717)

<a id="args-d3d3a108794e9e"></a> `SharedStorage`：原 tensor为 `mA`，tile为 `make_shape(Int<CTA_M>{}, Int<CTA_K>{})`，tile 坐标为 `make_coord(work_tile_info.M_idx, _, work_tile_info.L_idx)`。 [tgv_gemm.cuh 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L225)

<a id="args-b3d283e637c672"></a> `SharedStorage`：原 tensor为 `mB`，tile为 `make_shape(Int<CTA_N>{}, Int<CTA_K>{})`，tile 坐标为 `make_coord(work_tile_info.N_idx, _, work_tile_info.L_idx)`。 [tgv_gemm.cuh 第 341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L341)

<a id="args-c328d4131bc072"></a> `SharedStorage`：原 tensor为 `mBias`，tile为 `make_shape(Int<CTA_M>{}, Int<CTA_N>{})`，tile 坐标为 `make_coord(work_tile_info.M_idx, work_tile_info.N_idx, work_tile_info.L_idx)`。 [tgv_gemm.cuh 第 741 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L741)

<a id="args-5d1d3d2ae56d9d"></a> `SharedStorage`：原 tensor为 `mC`，tile为 `make_shape(Int<CTA_M>{}, Int<CTA_N>{})`，tile 坐标为 `make_coord(work_tile_info.M_idx, work_tile_info.N_idx, work_tile_info.L_idx)`。 [tgv_gemm.cuh 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L407)

<a id="args-4a54237b67bb38"></a> `SmemSwizzle`：原 tensor为 `gState_full`，tile为 `make_shape(Int<DIM_PER_WARP>{}, Int<DSTATE>{})`，tile 坐标为 `make_coord(warp, _0{})`。 [kernel_checkpointing_ssu_common.cuh 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L417)

<a id="args-c461411fa3bf87"></a> `SmemSwizzle`：原 tensor为 `sState_full`，tile为 `make_shape(Int<DIM_PER_WARP>{}, Int<DSTATE>{})`，tile 坐标为 `make_coord(warp, _0{})`。 [kernel_checkpointing_ssu_common.cuh 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L415)

<a id="args-c4edf3efa715aa"></a> `SrcTensor`：原 tensor为 `mK(_, _, get<2>(blk_coord_cache))`，tile为 `TileShapeQK{}`，tile 坐标为 `make_coord(_, _, _0{})`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L222)

<a id="args-5c1b36cf9799a3"></a> `SrcTensor`：原 tensor为 `mV(_, _, get<2>(blk_coord_cache))`，tile为 `TileShapePV{}`，tile 坐标为 `make_coord(_, _0{}, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [sm100_fmha_load_cpasync_warpspecialized.hpp 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L246)

<a id="args-f0ff32a0a258e1"></a> `TensorA`：原 tensor为 `mA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_mma_warpspecialized_emulated.hpp 第 1009 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L1009)

<a id="args-c3d86872abdebb"></a> `TensorA`：原 tensor为 `mB_nkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sm100_mma_warpspecialized_emulated.hpp 第 1010 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L1010)

<a id="args-0724c14ce63723"></a> `TensorMapC`：原 tensor为 `mC`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `coord_shape`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 524 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L524)

<a id="args-73dc294c370f1f"></a> `TensorMapC`：原 tensor为 `mC`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 524 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L524)

<a id="args-cb261edfcf3cba"></a> `TensorMapC`：原 tensor为 `mC_imag`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 466 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L466)

<a id="args-d33d208150d0f6"></a> `TensorMapC`：原 tensor为 `mC_real`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 465 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L465)

<a id="args-e92f29e4761624"></a> `TensorMapD`：原 tensor为 `mD`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `coord_shape`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 666 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L666)

<a id="args-9d5ab33ed6f9e6"></a> `TensorMapD`：原 tensor为 `mD`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 683 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L683)

<a id="args-d9279810e47ff2"></a> `TensorMapD`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(CtaTileMNK{})`，模式投影为 `make_coord(m_coord, n_coord)`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 744 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L744)

<a id="args-f882fc88cf0600"></a> `TensorMapD`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `make_coord(m_coord, n_coord)`。 [sm100_epilogue_array_tma_warpspecialized.hpp 第 763 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L763)

<a id="args-922ad7bd2342e1"></a> `TensorMapD`：原 tensor为 `mD_imag`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 641 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L641)

<a id="args-472df257413292"></a> `TensorMapD`：原 tensor为 `mD_real`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp 第 640 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L640)

<a id="args-dac91ebe046633"></a> `TensorMaps`：原 tensor为 `mA_mkl`，tile为 `TileShape{}`，tile 坐标为 `make_coord(_,_,_)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sm100_blockscaled_mma_array_warpspecialized.hpp 第 713 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L713)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
