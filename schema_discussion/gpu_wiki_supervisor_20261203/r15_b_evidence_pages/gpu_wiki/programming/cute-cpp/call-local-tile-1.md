# local_tile · 调用时的参数与作用域（1）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4a7f5eebeb356e"></a> 原 tensor为 `A`，tile为 `make_shape(Int<BlockM>{}, Int<BlockK>{})`，tile 坐标为 `make_coord(blockid, _)`。 [hgemv_cute.cu 第 59 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L59)

<a id="args-3838483ea99c04"></a> 原 tensor为 `A`，tile为 `make_tile(Int<BM>{}, Int<BK>{})`，tile 坐标为 `make_coord(iy, _)`。 [hgemm_mma_stage_tn_cute.cu 第 41 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L41)

<a id="args-662147ee1de6a7"></a> 原 tensor为 `A`，tile为 `make_tile(Int<kTileM>{}, Int<kTileK>{})`，tile 坐标为 `make_coord(itile_m, _)`。 [group_gemm_fp8.cu 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L101)

<a id="args-4fe7ce50e8546b"></a> 原 tensor为 `ABPre`，tile为 `make_shape(Int<BlockM>{}, Int<BlockK>{})`，tile 坐标为 `make_coord(blockid, _)`。 [hgemv_cute.cu 第 66 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L66)

<a id="args-4e0bbfb63da5e8"></a> 原 tensor为 `B`，tile为 `make_shape(Int<BlockM>{}, Int<BlockK>{})`，tile 坐标为 `make_coord(blockid, _)`。 [hgemv_cute.cu 第 61 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L61)

<a id="args-3383524cf38a37"></a> 原 tensor为 `B`，tile为 `make_shape(Int<BlockN>{}, Int<BlockK>{})`，tile 坐标为 `make_coord(blockid, _)`。 [hgemv_cute.cu 第 224 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L224)

<a id="args-52138c1736a8c3"></a> 原 tensor为 `B`，tile为 `make_tile(Int<BN>{}, Int<BK>{})`，tile 坐标为 `make_coord(ix, _)`。 [hgemm_mma_stage_tn_cute.cu 第 43 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L43)

<a id="args-f41a8abc9fab53"></a> 原 tensor为 `B`，tile为 `make_tile(Int<kTileN>{}, Int<kTileK>{})`，tile 坐标为 `make_coord(itile_n, _)`。 [group_gemm_fp8.cu 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L102)

<a id="args-a5f116ec4f6c25"></a> 原 tensor为 `C`，tile为 `make_shape(Int<BlockM>{}, Int<1>{})`，tile 坐标为 `make_coord(blockid, 0)`。 [hgemv_cute.cu 第 63 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L63)

<a id="args-6fc0281294ccb6"></a> 原 tensor为 `C`，tile为 `make_tile(Int<kTileN>{}, Int<kTileM>{})`，tile 坐标为 `make_coord(itile_n, itile_m)`。 [group_gemm_fp8.cu 第 104 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L104)

<a id="args-7cca1205ed4676"></a> 原 tensor为 `CPre`，tile为 `make_shape(Int<BlockM>{}, Int<1>{})`，tile 坐标为 `make_coord(blockid, _)`。 [hgemv_cute.cu 第 68 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L68)

<a id="args-8e342947153173"></a> 原 tensor为 `D`，tile为 `block_shape`，tile 坐标为 `block_coord`。 [tiled_copy_if.cu 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L75)

<a id="args-0959f6cfc55c2e"></a> 原 tensor为 `D`，tile为 `make_tile(Int<BM>{}, Int<BN>{})`，tile 坐标为 `make_coord(iy, ix)`。 [hgemm_mma_stage_tn_cute.cu 第 45 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L45)

<a id="args-8b49886194eccc"></a> 原 tensor为 `P`，tile为 `block_shape`，tile 坐标为 `block_coord`。 [tiled_copy_if.cu 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L76)

<a id="args-783c2cca9301fd"></a> 原 tensor为 `S`，tile为 `block_shape`，tile 坐标为 `block_coord`。 [tiled_copy_if.cu 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L74)

<a id="args-05d5624833571a"></a> 原 tensor为 `gC`，tile为 `tiler`，tile 坐标为 `0`。 [vectorization_auto.cu 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/vectorization_auto.cu#L54)

<a id="args-b866052d813e3a"></a> 原 tensor为 `g_offset`，tile为 `tile_shape`，tile 坐标为 `make_coord(_0{}, _)`。 [fmha_common.hpp 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/fmha_common.hpp#L63)

<a id="args-fe3b6b2be8d08c"></a> 原 tensor为 `g_sequence`，tile为 `tile_shape`，tile 坐标为 `make_coord(_, _0{})`。 [fmha_common.hpp 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/fmha_common.hpp#L50)

<a id="args-d15d2ec04832ab"></a> 原 tensor为 `mA`，tile为 `typename KT::TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [utils.cuh 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L186)

<a id="args-73a7c612ff345d"></a> 原 tensor为 `mB`，tile为 `typename KT::TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [utils.cuh 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L187)

<a id="args-c84c988f7b1885"></a> 原 tensor为 `mD_mn`，tile为 `make_shape(cute::Int<KT::kTileM>{}, cute::Int<KT::kTileN>{})`，tile 坐标为 `cta_coord`。 [utils.cuh 第 290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L290)

<a id="args-9b561f4ae81b21"></a> 原 tensor为 `mD_mnl`，tile为 `typename KT::TileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [utils.cuh 第 450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L450)

<a id="args-9669836e24f182"></a> 原 tensor为 `mK(_, bidh / params.h_h_k_ratio, _)`，tile为 `Shape<Int<kBlockN>`，tile 坐标为 `Int<kHeadDim>>{}`，模式投影为 `make_coord(_, 0)`。 [flash_fwd_kernel.h 第 148 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L148)

<a id="args-3189d32ee984c5"></a> 原 tensor为 `mLSE_slice`，tile为 `Shape<Int<kBlockM>>{}`，tile 坐标为 `make_coord(m_block)`。 [flash_fwd_kernel.h 第 47 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L47)

<a id="args-49417c1859099b"></a> 原 tensor为 `mO(_, bidh, _)`，tile为 `Shape<Int<kBlockM>`，tile 坐标为 `Int<kHeadDim>>{}`，模式投影为 `make_coord(m_block, 0)`。 [flash_fwd_kernel.h 第 99 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L99)

<a id="args-1b8dea320eac35"></a> 原 tensor为 `mQ(_, bidh, _)`，tile为 `Shape<Int<kBlockM>`，tile 坐标为 `Int<kHeadDim>>{}`，模式投影为 `make_coord(m_block, 0)`。 [flash_fwd_kernel.h 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L142)

<a id="args-bc52b28b9529f0"></a> 原 tensor为 `mSFA`，tile为 `typename KT::SFConfig::ScaleTileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [utils.cuh 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L249)

<a id="args-a163660f343d78"></a> 原 tensor为 `mSFB`，tile为 `typename KT::SFConfig::ScaleTileShape{}`，tile 坐标为 `make_coord(_, _, _)`，模式投影为 `Step<X`，`_1`，`_1>{}`。 [utils.cuh 第 251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L251)

<a id="args-fdf2d2e8737e17"></a> 原 tensor为 `mV(_, bidh / params.h_h_k_ratio, _)`，tile为 `Shape<Int<kBlockN>`，tile 坐标为 `Int<kHeadDim>>{}`，模式投影为 `make_coord(_, 0)`。 [flash_fwd_kernel.h 第 154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L154)

<a id="args-d0d5b7e08e1ba9"></a> 原 tensor为 `m_tensor(_, _, head_idx)`，tile为 `cute::make_shape(1, get<1>(tile_shape))`，tile 坐标为 `make_coord(offset, _0{})`。 [fmha_common.hpp 第 45 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/fmha_common.hpp#L45)

<a id="args-59f0d0e3f7b35b"></a> 原 tensor为 `m_tensor(_, _, head_idx)`，tile为 `cute::make_shape(get<0>(tile_shape), 1)`，tile 坐标为 `make_coord(_0{}, offset)`。 [fmha_common.hpp 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/fmha_common.hpp#L58)

<a id="args-1202b61666fc04"></a> 原 tensor为 `ref`，tile为 `rmem_tiler`，tile 坐标为 `0`。 [vectorization_auto.cu 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/vectorization_auto.cu#L91)

<a id="args-1d43dea4a0ef53"></a> 原 tensor为 `sOutputBuf`，tile为 `Shape<_64`，tile 坐标为 `_256>{}`，模式投影为 `make_coord(_0{}, warpgroup_idx)`。 [splitkv_mla.cuh 第 635 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L635)

<a id="args-f25ae5be5ab14a"></a> 原 tensor为 `tx`，tile为 `make_shape(Int<kNumElemPerThread>{})`，tile 坐标为 `make_coord(idx)`。 [vector_add.cu 第 25 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/vector_add.cu#L25)

<a id="args-8c439bbe3d49ba"></a> 原 tensor为 `ty`，tile为 `make_shape(Int<kNumElemPerThread>{})`，tile 坐标为 `make_coord(idx)`。 [vector_add.cu 第 27 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/vector_add.cu#L27)

<a id="args-13fa310cad961c"></a> 原 tensor为 `tz`，tile为 `make_shape(Int<kNumElemPerThread>{})`，tile 坐标为 `make_coord(idx)`。 [vector_add.cu 第 23 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/vector_add.cu#L23)

<a id="args-a4a96bcdd7aeb2"></a> `AccEngine`：原 tensor为 `coordCD`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L267)

<a id="args-6c70357d9272c8"></a> `AccEngine`：原 tensor为 `coordD`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L625)

<a id="args-666ef893671aac"></a> `AccEngine`：原 tensor为 `mC`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L252)

<a id="args-0980c085942963"></a> `AccEngine`：原 tensor为 `mC_imag`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L207)

<a id="args-98b057d097f696"></a> `AccEngine`：原 tensor为 `mC_real`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L206)

<a id="args-6156d03c13b4fe"></a> `AccEngine`：原 tensor为 `mD`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_nosmem.hpp 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_nosmem.hpp#L253)

<a id="args-1d71d4ffdb2e4e"></a> `AccEngine`：原 tensor为 `mD_imag`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L210)

<a id="args-e2353fda7e3919"></a> `AccEngine`：原 tensor为 `mD_real`，tile为 `cta_tiler`，tile 坐标为 `cta_coord_mnl`。 [sm100_epilogue_array_planar_complex_nosmem.hpp 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L209)

<a id="args-b3523338d8e3a6"></a> `AccLayout`：原 tensor为 `mD`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_tma_warpspecialized.hpp 第 615 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L615)

<a id="args-6d791349fb4644"></a> `AccLayout`：原 tensor为 `mD_crd`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `make_coord(m_coord, n_coord)`。 [sm100_epilogue_tma_warpspecialized.hpp 第 695 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L695)

<a id="args-396688dd316479"></a> `AccLayout`：原 tensor为 `mD_imag`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L555)

<a id="args-90d87cc99a6a4b"></a> `AccLayout`：原 tensor为 `mD_real`，tile为 `take<0`，tile 坐标为 `2>(cta_tile_mnk)`，模式投影为 `coord_shape`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 554 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L554)

<a id="args-8f1fb155362989"></a> `AdaBlockwiseGemmKernel`：原 tensor为 `mA_mk`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cta_coord`，模式投影为 `cute::Step<_1`，`X`，`_1>{}`。 [sm89_fp8_gemm_1d1d.cuh 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L99)

<a id="args-290fab5be56f5a"></a> `AdaBlockwiseGemmKernel`：原 tensor为 `mB_nk`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cta_coord`，模式投影为 `cute::Step<X`，`_1`，`_1>{}`。 [sm89_fp8_gemm_1d1d.cuh 第 101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L101)

<a id="args-fff335cc4e3868"></a> `AdaBlockwiseGemmKernel`：原 tensor为 `mO`，tile为 `typename KT::TileShape{}`，tile 坐标为 `cta_coord`，模式投影为 `cute::Step<cute::_1`，`cute::_1`，`X>{}`。 [sm89_fp8_gemm_1d1d.cuh 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L155)

<a id="args-eab78d63ca2234"></a> `AdaBlockwiseGemmKernel`：原 tensor为 `mSFA_mk`，tile为 `typename KT::ScalePerTileShape{}`，tile 坐标为 `cta_coord`，模式投影为 `cute::Step<_1`，`X`，`_1>{}`。 [sm89_fp8_gemm_1d1d.cuh 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L103)

<a id="args-4bad181d6f5584"></a> `AdaBlockwiseGemmKernel`：原 tensor为 `mSFB_nk`，tile为 `typename KT::ScalePerTileShape{}`，tile 坐标为 `cta_coord`，模式投影为 `cute::Step<X`，`_1`，`_1>{}`。 [sm89_fp8_gemm_1d1d.cuh 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L105)

<a id="args-54d2c2d4a94f75"></a> `Alpha`：原 tensor为 `mA`，tile为 `cta_tiler`，tile 坐标为 `cta_coord`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [sgemm_2.cu 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L93)

<a id="args-06ee7b68704792"></a> `Alpha`：原 tensor为 `mA`，tile为 `mma_tiler`，tile 坐标为 `mma_coord`，模式投影为 `Step<_1`，`X`，`_1>{}`。 [01_mma_sm100.cu 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L170)

<a id="args-69d5810d9243b1"></a> `Alpha`：原 tensor为 `mB`，tile为 `cta_tiler`，tile 坐标为 `cta_coord`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [sgemm_2.cu 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L94)

<a id="args-ca586ecb1e152f"></a> `Alpha`：原 tensor为 `mB`，tile为 `mma_tiler`，tile 坐标为 `mma_coord`，模式投影为 `Step< X`，`_1`，`_1>{}`。 [01_mma_sm100.cu 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L171)

<a id="args-72589020e8d494"></a> `Alpha`：原 tensor为 `mC`，tile为 `cta_tiler`，tile 坐标为 `cta_coord`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [sgemm_2.cu 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L95)

<a id="args-fa198a3849600c"></a> `Alpha`：原 tensor为 `mC`，tile为 `mma_tiler`，tile 坐标为 `mma_coord`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [01_mma_sm100.cu 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L172)

<a id="args-43fbbfc757f6d1"></a> `Alpha`：原 tensor为 `mD`，tile为 `mma_tiler`，tile 坐标为 `mma_coord`，模式投影为 `Step<_1`，`_1`，`X>{}`。 [01_mma_sm100.cu 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L173)

<a id="args-5426f529be6732"></a> `AmpereUnpredicatedFprop`：原 tensor为 `mAct`，tile为 `TilerAct{}`，tile 坐标为 `make_coord(_,_)`。 [ampere_conv_kernel.h 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L210)

<a id="args-f8078902c98e6d"></a> `AmpereUnpredicatedFprop`：原 tensor为 `mFlt`，tile为 `TilerFlt{}`，tile 坐标为 `make_coord(_,_)`。 [ampere_conv_kernel.h 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L209)

<a id="args-4ee5e8f1e9a22d"></a> `AmpereUnpredicatedFprop`：原 tensor为 `mOut`，tile为 `TilerOut{}`，tile 坐标为 `make_coord(_,_)`。 [ampere_conv_kernel.h 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L211)

<a id="args-0e8f0f2cd06a0f"></a> `Arguments`：原 tensor为 `A`，tile为 `make_tile(Int<kCTAM>{}, Int<kCTAK>{})`，tile 坐标为 `make_coord(tile_id_m, _)`。 [naive_ws_hgemm_sm8x.cu 第 394 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L394)

<a id="args-0366029e34a60c"></a> `Arguments`：原 tensor为 `B`，tile为 `make_tile(Int<kCTAN>{}, Int<kCTAK>{})`，tile 坐标为 `make_coord(tile_id_n, _)`。 [naive_ws_hgemm_sm8x.cu 第 397 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L397)

[返回local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
