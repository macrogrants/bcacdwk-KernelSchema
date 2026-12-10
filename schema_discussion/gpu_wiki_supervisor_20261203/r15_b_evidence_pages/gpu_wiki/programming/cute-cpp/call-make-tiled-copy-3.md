# make_tiled_copy · 调用时的参数与作用域（3）

按  操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6264d1849b83fc"></a> `SM75_CuTe_Turing, Movm`：copy atom为 `Copy_Atom<SM75_U32x1_MOVM_T`，目标分片/映射为 `uint32_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_1>>{}`。 [movm.cu 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/turing/movm.cu#L137)

<a id="args-3adf307c0784c9"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U16x2_LDSM_T`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>>{}`，`Layout<Shape<_2`，`_1>>{}`。 [ldsm.cu 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L369)

<a id="args-6cf3bb332d5092"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U16x4_LDSM_T`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>>{}`，`Layout<Shape<_4`，`_1>>{}`。 [ldsm.cu 第 391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L391)

<a id="args-9030e243a618d3"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U16x8_LDSM_T`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>>{}`，`Layout<Shape<_8`，`_1>>{}`。 [ldsm.cu 第 413 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L413)

<a id="args-0890ab06a7c36f"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U32x1_LDSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [ldsm.cu 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L281)

<a id="args-6a11f321843eca"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U32x1_LDSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [ldsm.cu 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L193)

<a id="args-3eb20a8f24092e"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [ldsm.cu 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L303)

<a id="args-ce4ebac472528b"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [ldsm.cu 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L215)

<a id="args-41be1a7f765c85"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [ldsm.cu 第 325 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L325)

<a id="args-9391277aecb61d"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [ldsm.cu 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L237)

<a id="args-5501d86539fa61"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<UniversalCopy<uint16_t>`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [ldsm.cu 第 347 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L347)

<a id="args-402393e66c4581"></a> `SM80_CuTe_Ampere, Ldsm`：copy atom为 `Copy_Atom<UniversalCopy<uint16_t>`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [ldsm.cu 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/ldsm.cu#L259)

<a id="args-a4516a3a047b38"></a> `SM80_CuTe_tiled_cp_async, no_swizzle_k_single_tile`：copy atom为 `copy_atom{}`，目标分片/映射为 `thr_layout{}`，值或线程布局为 `val_layout{}`。 [tiled_cp_async.cu 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L80)

<a id="args-01a2285016a908"></a> `SM80_CuTe_tiled_cp_async, no_swizzle_mn_single_tile`：copy atom为 `copy_atom{}`，目标分片/映射为 `thr_layout{}`，值或线程布局为 `val_layout{}`。 [tiled_cp_async.cu 第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L57)

<a id="args-1bac9068246c43"></a> `SM80_CuTe_tiled_cp_async, swizzle_k_single_tile`：copy atom为 `copy_atom{}`，目标分片/映射为 `thr_layout{}`，值或线程布局为 `val_layout{}`。 [tiled_cp_async.cu 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L118)

<a id="args-d404a20a0504eb"></a> `SM80_CuTe_tiled_cp_async, swizzle_mn_single_tile`：copy atom为 `copy_atom{}`，目标分片/映射为 `thr_layout{}`，值或线程布局为 `val_layout{}`。 [tiled_cp_async.cu 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async.cu#L93)

<a id="args-3a7ba38e70dd92"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U16x2_STSM_T`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>>{}`，`Layout<Shape<_2`，`_1>>{}`。 [stsm.cu 第 363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L363)

<a id="args-81fadec4c86979"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U16x4_STSM_T`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>>{}`，`Layout<Shape<_4`，`_1>>{}`。 [stsm.cu 第 385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L385)

<a id="args-e7775ae21292ac"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U16x8_STSM_T`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>>{}`，`Layout<Shape<_8`，`_1>>{}`。 [stsm.cu 第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L407)

<a id="args-a90a8cb94685fd"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U32x1_STSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [stsm.cu 第 275 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L275)

<a id="args-631f446eda91e4"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U32x1_STSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [stsm.cu 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L187)

<a id="args-6335edd98cd8b5"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U32x2_STSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [stsm.cu 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L297)

<a id="args-a8efb1a550af8e"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U32x2_STSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [stsm.cu 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L209)

<a id="args-2fd1765b869e9c"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [stsm.cu 第 319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L319)

<a id="args-b5a39e1e0f234e"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [stsm.cu 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L231)

<a id="args-c7bf5ab4ccd9fa"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<UniversalCopy<uint16_t>`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_2>>{}`，`Layout<Shape< _2`，`_4>>{}`。 [stsm.cu 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L341)

<a id="args-8f4a995385ee5d"></a> `SM90_CuTe_Hopper, Stsm`：copy atom为 `Copy_Atom<UniversalCopy<uint16_t>`，目标分片/映射为 `uint16_t>{}`，值或线程布局为 `Layout<Shape<_32`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [stsm.cu 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/stsm.cu#L253)

<a id="args-71269b3c5a6318"></a> `Sm120BlockScaledR2GStoreConfig`：copy atom为 `SmemCopyAtomS2R{}`，目标分片/映射为 `Layout<Shape<_32`，值或线程布局为 `_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape<_1`，`_8>>{}`。 [builder.cuh 第 449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L449)

<a id="args-a8e83af61ebcf3"></a> `Sm120BlockScaledSwapABR2GStoreConfig`：copy atom为 `SmemCopyAtomS2R{}`，目标分片/映射为 `Layout<Shape<_32`，值或线程布局为 `_8>`，`Stride<_1`，`_32>>{}`，`Layout<Shape<_4`，`Int<kTileN / 8>>>{}`。 [builder.cuh 第 511 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L511)

<a id="args-c784be384d41cf"></a> `SmemSwizzle`：copy atom为 `Copy_Atom<Copy_prop::Atom`，目标分片/映射为 `state_t>{}`，值或线程布局为 `Layout<Shape<_4`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape<_1`，`Int<VAL_COLS>>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L422)

<a id="args-78771429552fa2"></a> `SmemSwizzle`：copy atom为 `Copy_Atom<Copy_prop::Atom`，目标分片/映射为 `state_t>{}`，值或线程布局为 `ThrLayout{}`，`Layout<Shape<_1`，`Int<VAL_COLS>>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L445)

<a id="args-0e166434992664"></a> `SmemSwizzle`：copy atom为 `Copy_Atom<Copy_prop::AtomZFill`，目标分片/映射为 `input_t>{}`，值或线程布局为 `ThrLayout{}`，`Layout<Shape<_1`，`Int<VAL_COLS_PER_THREAD>>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L367)

<a id="args-00d3dedb3c90aa"></a> `SmemTransposeFP8_64x64`：copy atom为 `Copy_Atom<SM75_U16x8_LDSM_T`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<ldsm_thread_shape>{}`，`Layout<ldsm_value_shape`，`ldsm_value_stride>{}`。 [kernel_traits.cuh 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L110)

<a id="args-9e7475615b8fd0"></a> `SmemTransposeFP8_64x64`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<stsm_thread_shape>{}`，`Layout<stsm_value_shape`，`stsm_value_stride>{}`。 [kernel_traits.cuh 第 119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L119)

<a id="args-3be1fc93cce404"></a> `TensorTransposedSmemB`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `ElementB>{}`，值或线程布局为 `WarpThreadLayout`，`Layout<_1>{}`。 [sm90_wgmma_transpose.hpp 第 370 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L370)

<a id="args-2b4d3ae1072d7a"></a> `TensorTransposedSmemB`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `ElementB>{}`，值或线程布局为 `WarpgroupThreadLayout`，`Layout<_1>{}`。 [sm90_wgmma_transpose.hpp 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L202)

<a id="args-a017307c8baec0"></a> `TmaParams`：copy atom为 `GmemTileCopyAtomInv{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerStore>>>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 831 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L831)

<a id="args-b3dd82b37646db"></a> `ValLayout`：copy atom为 `Copy_Atom<Args...> const& copy_atom`，目标分片/映射为 `ThrLayout          const& thr_layout = {}`，值或线程布局为 `ValLayout          const& val_layout = {}`。 [copy_atom.hpp 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L495)

<a id="args-71329b958d98ab"></a> `ValLayout`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `T>{}`，值或线程布局为 `thr_layout`，`val_layout`。 [mixed_dtype_utils.hpp 第 490 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L490)

<a id="args-2168f498ee85a6"></a> `alignas`：copy atom为 `Copy_Atom<SM75_U16x8_LDSM_T`，目标分片/映射为 `T>{}`，值或线程布局为 `thr_layout`，`val_layout`，`tiler`。 [util_kernels.cuh 第 792 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L792)

<a id="args-80dcafa33f11df"></a> `alignas`：copy atom为 `R2SCopyAtom{}`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`，`tiler`。 [util_kernels.cuh 第 753 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L753)

<a id="args-0f84806a588cd2"></a> `alignas`：copy atom为 `copy_atom`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`，`tiler`。 [util_kernels.cuh 第 808 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L808)

<a id="args-663a3a5add5ca2"></a> `has_decay`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `input_t>{}`，值或线程布局为 `Layout<Shape<_8`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape<_1`，`_8>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 1640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1640)

<a id="args-4d05d2bff44d16"></a> `has_decay`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `input_t>{}`，值或线程布局为 `ThrLayoutX{}`，`Layout<Shape<_1`，`_8>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 1582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1582)

<a id="args-c7356d664ef10e"></a> `has_decay`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `state_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape<_1`，`Int<VAL_COLS>>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 1540 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1540)

<a id="args-5eca4ff803377b"></a> `traits_vec_t`：copy atom为 `Copy_Atom<Args...> const &copy_atom`，目标分片/映射为 `ThrLayout const &thr_layout`，值或线程布局为 `ValLayout const &val_layout`，`Tiler const &tiler`。 [utils.cuh 第 623 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L623)

<a id="args-3d7a0f42e1d7e2"></a> `traits_vec_t`：copy atom为 `Copy_Atom<SM75_U16x8_LDSM_T`，目标分片/映射为 `T>{}`，值或线程布局为 `make_layout(make_shape(Int<4>{}, Int<8>{}, Int<1>{}, Int<1>{}), make_stride(Int<1>{}, Int<4>{}, Int<0>{}, Int<0>{}))`，`make_layout(make_shape(Int<2>{}, Int<2>{}, m, n), make_stride(Int<2>{}, Int<1>{}, Int<4>{}, Int<4>{} * m))`。 [utils.cuh 第 489 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L489)

<a id="args-a5d2b6fe511716"></a> `traits_vec_t`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `T>{}`，值或线程布局为 `make_layout(make_shape(Int<4>{}, Int<8>{}, Int<1>{}, Int<1>{}), make_stride(Int<1>{}, Int<4>{}, Int<0>{}, Int<0>{}))`，`make_layout(make_shape(Int<4>{}, Int<2>{}, mt, nt), make_stride(Int<1>{}, Int<4>{}, Int<8>{}, Int<8>{}))`。 [utils.cuh 第 496 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L496)

[返回make_tiled_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
