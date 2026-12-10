# logical_divide · 调用时的参数与作用域（1）

把原 mode 按给定 tiler 分解为 tile 内与剩余坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8d41d856d319d8"></a> 原布局或 tensor为 `CLayout{}`，tiler为 `tiler`。 [collective_inverse.hpp 第 89 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L89)

<a id="args-f2865f2db46b2f"></a> 原布局或 tensor为 `layout(u128_tensor)`，tiler为 `Tile<Layout<Int<SwizzleAtomMNSize>>`，`Layout<Int<SwizzleAtomKSize>>>{}`。 [mma_traits_sm100.hpp 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L252)

<a id="args-e8902f16f2f93d"></a> 原布局或 tensor为 `layout(u128_tensor)`，tiler为 `Tile<Layout<Int<W>`，`_1>`，`Layout<Int<8>`，`_1>>{}`。 [mma_traits_sm90_gmma.hpp 第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L242)

<a id="args-6670b9c0897cd8"></a> 原布局或 tensor为 `layout(u128_tensor)`，tiler为 `Tile<Layout<_8`，`_1>`，`Layout<_2`，`_1>>{}`。 [mma_traits_sm100.hpp 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L287)

<a id="args-bc82c15a87d925"></a> 原布局或 tensor为 `layout(u128_tensor)`，tiler为 `make_tile(Layout<Int<SwizzleAtomMNSize>, _1>{}, Layout<Int<SwizzleAtomKSize>,  _1>{})`。 [mma_traits_sm100.hpp 第 218 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L218)

<a id="args-c2732099472864"></a> 原布局或 tensor为 `layout(u128_tensor)`，tiler为 `make_tile(Layout<Int<W>,_1>{}, Layout<Int<8>,_1>{})`。 [mma_traits_sm90_gmma.hpp 第 235 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L235)

<a id="args-867475667b60cb"></a> 原布局或 tensor为 `layout(u128_tensor)`，tiler为 `make_tile(Layout<_8,_1>{}, Layout<_2,_1>{})`。 [mma_traits_sm90_gmma.hpp 第 270 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L270)

<a id="args-8991c2459dcb23"></a> 原布局或 tensor为 `layoutA`，tiler为 `layoutB`。 [logical_divide.cpp 第 47 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L47)

<a id="args-76d07c3cf596d1"></a> 原布局或 tensor为 `taccOcO`，tiler为 `Shape<_2>{}`。 [flash_fwd_kernel.h 第 471 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L471)

<a id="args-00f2dfff9cf1b8"></a> `A`：原布局或 tensor为 `ComposedLayout<A`，tiler为 `O`，`B> const& a`，`Tiler                 const& b`。 [layout_composed.hpp 第 448 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L448)

<a id="args-b02aab5ea94951"></a> `A`：原布局或 tensor为 `a.layout_b()`，tiler为 `b`。 [layout_composed.hpp 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L451)

<a id="args-575f7e70e7ed70"></a> `Allreduce`：原布局或 tensor为 `acc_layout`，tiler为 `Shape<X`，`X`，`_2>{}`。 [utils.h 第 188 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L188)

<a id="args-51c61d8643f287"></a> `Allreduce`：原布局或 tensor为 `acc_layout`，tiler为 `Shape<_2>{}`。 [utils.h 第 139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L139)

<a id="args-c377e777f976f9"></a> `Allreduce`：原布局或 tensor为 `get<0`，tiler为 `2>(acc_layout)`，`Tile<Layout<Shape<_2`，`_2>>>{}`。 [utils.h 第 169 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L169)

<a id="args-6c16e7b4ff9542"></a> `Allreduce`：原布局或 tensor为 `get<0`，tiler为 `2>(acc_layout)`，`Tile<_2>{}`。 [utils.h 第 163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L163)

<a id="args-75a6ce0ac087bd"></a> `Allreduce`：原布局或 tensor为 `tCrA`，tiler为 `Shape<cute::Underscore`，`Int<MMA_M>>{}`。 [utils.h 第 263 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L263)

<a id="args-09bafd7f86b9e1"></a> `Allreduce`：原布局或 tensor为 `tCrB`，tiler为 `Shape<cute::Underscore`，`Int<MMA_M>>{}`。 [utils.h 第 266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L266)

<a id="args-88d33d8120e7fc"></a> `Allreduce`：原布局或 tensor为 `tCrC`，tiler为 `Shape<cute::Underscore`，`Int<MMA_M>>{}`。 [utils.h 第 261 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L261)

<a id="args-0e5c0c3d3b2bb0"></a> `CheckpointingSsuStorage8bit`：原布局或 tensor为 `acc_layout`，tiler为 `Shape<X`，`X`，`_2>{}`。 [kernel_checkpointing_ssu_8bit.cuh 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L183)

<a id="args-400d92e3d9dfb6"></a> `CollectiveInverse`：原布局或 tensor为 `mat_32x32_2x2`，tiler为 `Shape<_16`，`_16>{}`。 [collective_inverse.hpp 第 1043 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1043)

<a id="args-308755f87e97cf"></a> `CollectiveInverseTF32`：原布局或 tensor为 `mat_32x32_2x2`，tiler为 `Shape<_16`，`_16>{}`。 [collective_inverse.hpp 第 606 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L606)

<a id="args-663ead71fc925c"></a> `CollectiveMma`：原布局或 tensor为 `SmemLayoutSFB_{}`，tiler为 `select<1`，`2>(TileShape{})`。 [sm120_blockscaled_mma_tma.hpp 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L214)

<a id="args-9e3caefb81b353"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `tCgBuf_flt`，tiler为 `FltFrgSizePerLaneM`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1427)

<a id="args-f7da4e744bae69"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `tCrRow_flt`，tiler为 `FltFrgSizePerLaneM`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1428 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1428)

<a id="args-f9eafc669b2c6a"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `tCrRow_frg`，tiler为 `FrgSizePerLaneM`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1338)

<a id="args-5768510adbd021"></a> `ConsumerStoreCallbacks`：原布局或 tensor为 `tCsBuf_flt`，tiler为 `FltFrgSizePerLaneM`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1456 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1456)

<a id="args-e0fcd8f65871dc"></a> `CopyPolicy`：原布局或 tensor为 `dst`，tiler为 `common_layout`。 [cooperative_copy.hpp 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L162)

<a id="args-9279ee921e4034"></a> `CopyPolicy`：原布局或 tensor为 `dst_a`，tiler为 `tiler_vt`。 [cooperative_copy.hpp 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L262)

<a id="args-f63ffa76ab17cb"></a> `CopyPolicy`：原布局或 tensor为 `src`，tiler为 `common_layout`。 [cooperative_copy.hpp 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L161)

<a id="args-ded41fd43bcb2a"></a> `CopyPolicy`：原布局或 tensor为 `src_a`，tiler为 `tiler_vt`。 [cooperative_copy.hpp 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L261)

<a id="args-9e275a5ab47165"></a> `CuTe_core, Logical_divide`：原布局或 tensor为 `layout`，tiler为 `tile`。 [logical_divide.cpp 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L190)

<a id="args-e6507f93b60f75"></a> `CuTe_core, WeaklyCongruent`：原布局或 tensor为 `make_layout(shape(a))`，tiler为 `b`。 [int_tuple.cpp 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L96)

<a id="args-19938a3e73bfd7"></a> `DilationStride`：原布局或 tensor为 `tma_layout_trunc`，tiler为 `safe_div(size(tma_layout_trunc), num_multicast)`。 [copy_traits_sm90_im2col.hpp 第 640 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L640)

<a id="args-a0a4ecbca2cf2c"></a> `DilationStride`：原布局或 tensor为 `tma_layout_trunc`，tiler为 `shape_div(size(tma_layout_trunc), num_multicast)`。 [copy_traits_sm90_im2col.hpp 第 629 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L629)

<a id="args-2a5842cab8bfde"></a> `DstEngine`：原布局或 tensor为 `Tensor    && tensor`，tiler为 `Tiler const& tiler`。 [tensor_impl.hpp 第 923 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L923)

<a id="args-f8b85dd2c4f353"></a> `DstEngine`：原布局或 tensor为 `src`，tiler为 `tiler`。 [copy.hpp 第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/copy.hpp#L399)

<a id="args-1c98739de461db"></a> `DstEngine`：原布局或 tensor为 `tensor.layout()`，tiler为 `tiler`。 [tensor_impl.hpp 第 927 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L927)

<a id="args-f098f5c63dbd4b"></a> `ETensor`：原布局或 tensor为 `etensor`，tiler为 `t_tile`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L679)

<a id="args-fb606d44fe9cce"></a> `GEngine`：原布局或 tensor为 `layout_v`，tiler为 `tma_layout_v`。 [copy_traits_sm90_tma.hpp 第 1418 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L1418)

<a id="args-72ec942eb16fe9"></a> `MMA_Traits`：原布局或 tensor为 `sfatensor`，tiler为 `t_tile`。 [cute_extension.h 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L408)

<a id="args-e1d10a4c2d7aae"></a> `MMA_Traits`：原布局或 tensor为 `sfbtensor`，tiler为 `t_tile`。 [cute_extension.h 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L435)

<a id="args-5b6974b78703c7"></a> `MetadataOneChunk2to4`：原布局或 tensor为 `cACsAC`，tiler为 `make_shape(_, OneChunkSizeAC{})`。 [sm90_sparse_gemm_compressor.hpp 第 355 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L355)

<a id="args-8ca07074db5c2e"></a> `MetadataOneChunk2to4`：原布局或 tensor为 `cAsA`，tiler为 `make_shape(_, OneChunkSizeA{})`。 [sm90_sparse_gemm_compressor.hpp 第 354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L354)

<a id="args-1029b4950db40d"></a> `MetadataOneChunk2to4`：原布局或 tensor为 `cEsE_chunk`，tiler为 `make_shape(_, OneChunkSizeE{})`。 [sm90_sparse_gemm_compressor.hpp 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L356)

<a id="args-2c0ef8653d75b5"></a> `Params`：原布局或 tensor为 `cD_bcl(blk_idx,_,_)`，tiler为 `make_shape(Int<128>{},_)`。 [reference_ssd_cumsum.hpp 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L152)

<a id="args-afed8895abf939"></a> `Params`：原布局或 tensor为 `group_modes<1`，tiler为 `rank(tTranssV_) - 1>(tTranssV_)`，`Shape<Underscore`，`Int<Transpose_ILP>>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 720 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L720)

<a id="args-6951f2d2a2798e"></a> `Params`：原布局或 tensor为 `group_modes<1`，tiler为 `rank(tTranssVt_) - 1>(tTranssVt_)`，`Shape<Underscore`，`Int<Transpose_ILP>>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 719 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L719)

<a id="args-40a0ed67084b37"></a> `Params`：原布局或 tensor为 `mC_bcl(blk_idx,_,_)`，tiler为 `make_shape(Int<128>{},_)`。 [reference_ssd_cumsum.hpp 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L151)

<a id="args-dc09b3323c5cfe"></a> `Params`：原布局或 tensor为 `mD_bcl(blk_idx,_,_)`，tiler为 `make_shape(Int<128>{},_)`。 [reference_ssd_cumsum.hpp 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/reference/reference_ssd_cumsum.hpp#L150)

<a id="args-1aeb98fbaafa24"></a> `Params`：原布局或 tensor为 `sfatensor`，tiler为 `t_tile`。 [sm120_blockscaled_mma_tma.hpp 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L446)

<a id="args-d6b9480df12d7c"></a> `Params`：原布局或 tensor为 `sfbtensor`，tiler为 `t_tile`。 [sm120_blockscaled_mma_tma.hpp 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L481)

<a id="args-9d47bb9c480dc5"></a> `Params`：原布局或 tensor为 `tOcO`，tiler为 `make_layout(make_shape(_128{}, Int<kCorrectionTileSize>{}))`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 816 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L816)

<a id="args-a2fb16be0e376e"></a> `Params`：原布局或 tensor为 `tOsO`，tiler为 `make_layout(make_shape(_128{}, Int<kCorrectionTileSize>{}))`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 817 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L817)

<a id="args-81140cb42674cd"></a> `Params`：原布局或 tensor为 `tOtO`，tiler为 `make_layout(make_shape(_128{}, Int<kCorrectionTileSize>{}))`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 815 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L815)

<a id="args-ddfb8c3eba4b52"></a> `Params`：原布局或 tensor为 `tensor`，tiler为 `t_tile`。 [sm120_sparse_mma_tma.hpp 第 405 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L405)

<a id="args-2089a0ff609baf"></a> `Params`：原布局或 tensor为 `tensorA`，tiler为 `make_shape(_, TileStepA{}, _)`。 [sm90_sparse_gemm_compressor_legacy.hpp 第 439 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L439)

<a id="args-d8473f3cba8bbd"></a> `Params`：原布局或 tensor为 `tensorAc`，tiler为 `make_shape(_, TileStepAc{}, _)`。 [sm90_sparse_gemm_compressor_legacy.hpp 第 440 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L440)

<a id="args-84aee278603bee"></a> `Params`：原布局或 tensor为 `thr_mma_SdP.partition_C(sLSEMma)`，tiler为 `Shape<_2>{}`。 [mainloop_bwd_sm80.hpp 第 517 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L517)

<a id="args-30832d990b8f29"></a> `Params`：原布局或 tensor为 `thr_mma_SdP.partition_C(sdPsumMma)`，tiler为 `Shape<_2>{}`。 [mainloop_bwd_sm80.hpp 第 521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L521)

<a id="args-9db7a317697a31"></a> `ProblemShape`：原布局或 tensor为 `tOcO`，tiler为 `make_layout(make_shape(_128{}, Int<kCorrectionTileSize>{}))`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 766 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L766)

<a id="args-935fb5dfc9fe83"></a> `ProblemShape`：原布局或 tensor为 `tOsO`，tiler为 `make_layout(make_shape(_128{}, Int<kCorrectionTileSize>{}))`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 768 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L768)

<a id="args-ba8516254d9573"></a> `ProblemShape`：原布局或 tensor为 `tOtO`，tiler为 `make_layout(make_shape(_128{}, Int<kCorrectionTileSize>{}))`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 764 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L764)

<a id="args-99054c0ad465e3"></a> `SEngine`：原布局或 tensor为 `layout_v`，tiler为 `tma_layout_v`。 [copy_traits_sm90_tma.hpp 第 1432 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1432)

<a id="args-dfbca0c9ac6502"></a> `Shape`：原布局或 tensor为 `filter_layout`，tiler为 `right_inverse(filter_layout)`。 [layout.hpp 第 1909 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1909)

<a id="args-8187d2234e7138"></a> `Sm120BlockScaledSFConfig`：原布局或 tensor为 `sfatensor`，tiler为 `t_tile`。 [builder.cuh 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L166)

[返回logical_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
