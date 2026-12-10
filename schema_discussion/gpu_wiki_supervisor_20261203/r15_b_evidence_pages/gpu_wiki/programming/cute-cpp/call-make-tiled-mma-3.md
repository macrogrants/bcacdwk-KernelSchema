# make_tiled_mma · 调用时的参数与作用域（3）

用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-87a0d3bbde6890"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F8F6F4_2x1SM_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 759 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L759)

<a id="args-85248d5c2853dd"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F8F6F4_SS< ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`cute::UMMA::ScaleIn::One`，`cute::UMMA::ScaleIn::One>{}`。 [sm100_common.inl 第 737 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L737)

<a id="args-5be3ac0c6054d9"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F8F6F4_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 727 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L727)

<a id="args-791aefdab14cc7"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_MXF4_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SFVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_blockscaled_umma_builder.inl 第 500 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L500)

<a id="args-fc35a0ce357647"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_MXF4_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SFVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_blockscaled_umma_builder.inl 第 453 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L453)

<a id="args-f25f7b77feb70e"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_MXF8F6F4_2x1SM_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_blockscaled_umma_builder.inl 第 495 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L495)

<a id="args-60db00ab48668a"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_MXF8F6F4_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_blockscaled_umma_builder.inl 第 448 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L448)

<a id="args-5013022c9e11eb"></a> `LayoutB`：atom为 `mma_atom`。 [mma_atom.hpp 第 1087 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L1087)

<a id="args-e44878e52200c8"></a> `Params`：atom为 `MMA_BF16{}`，线程布局为 `Layout<Shape<_1`，排列为 `_2`，`_1>>{}`，`TileShape_SubChunk{}`。 [mainloop_kda_fwd.hpp 第 1470 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1470)

<a id="args-2b9164591e7b17"></a> `Params`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_2`，`_1>>{}`，`TileShape_SubChunk{}`。 [mainloop_kda_fwd.hpp 第 1466 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1466)

<a id="args-4af62df83e107e"></a> `Permutations`：atom为 `MMA_Atom<MMA_Op> const& mma_atom`，线程布局为 `MMAThrLayout     const& thr_layout   = {}`，排列为 `Permutations     const& permutations = {}`。 [mma_atom.hpp 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L531)

<a id="args-4ea6cc4273ff8a"></a> `Permutations`：atom为 `MMA_Atom<MMA_Op>{}`，线程布局为 `thr_layout`，排列为 `permutations`。 [mma_atom.hpp 第 553 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L553)

<a id="args-c000806f1a643f"></a> `Permutations`：atom为 `MMA_Op       const&`，线程布局为 `MMAThrLayout const& thr_layout   = {}`，排列为 `Permutations const& permutations = {}`。 [mma_atom.hpp 第 548 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L548)

<a id="args-92467b4808716b"></a> `Permutations`：atom为 `mma_atom`。 [mma_atom.hpp 第 746 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L746)

<a id="args-05919add29e3e8"></a> `PermutationsMNK`：atom为 `SM75_16x8x8_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [mma_tile_tex.cc 第 342 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L342)

<a id="args-73505e4f7c0d42"></a> `PermutationsMNK`：atom为 `SM75_16x8x8_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_2`，`_1>>{}`。 [mma_tile_tex.cc 第 351 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L351)

<a id="args-9aaae60cd44d99"></a> `PermutationsMNK`：atom为 `SM75_16x8x8_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_4`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_2`，`_2>>{}`。 [mma_tile_tex.cc 第 360 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L360)

<a id="args-e1dd4ff1ea730a"></a> `PermutationsMNK`：atom为 `SM80_16x8x16_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [mma_tile_tex.cc 第 333 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L333)

<a id="args-faffaafa954e9d"></a> `PermutationsMNK`：atom为 `SM80_16x8x16_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_2`，`_1>>{}`。 [mma_tile_tex.cc 第 306 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L306)

<a id="args-a65e2bc37e8fd5"></a> `PermutationsMNK`：atom为 `SM80_16x8x16_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_2`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_2`，`_1>>{}`。 [mma_tile_tex.cc 第 315 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L315)

<a id="args-0e9a9790942f90"></a> `PermutationsMNK`：atom为 `SM80_16x8x16_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_4`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [mma_tile_tex.cc 第 324 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L324)

<a id="args-3e6dc2a185e135"></a> `PermutationsMNK`：atom为 `SM80_16x8x16_F32F16F16F32_TN{}`，线程布局为 `Layout<Shape<_4`，排列为 `_1`，`_1>>{}`，`Layout<Shape<_1`，`_2`，`_1>>{}`。 [mma_tile_tex.cc 第 297 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L297)

<a id="args-e545ff43dfb3b2"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative, 128x128x128_1x1x1`：atom为 `GMMA::rs_op_selector< ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L86)

<a id="args-8afae42f4beae4"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative, 128x128x128_2x1x1`：atom为 `GMMA::rs_op_selector< ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L162)

<a id="args-d97d2bacc8dd01"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative, 128x192x64_1x1x1`：atom为 `GMMA::rs_op_selector< ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L86)

<a id="args-6d55ddd0e01f99"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative, 128x192x64_2x1x1`：atom为 `GMMA::rs_op_selector< ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L162)

<a id="args-2eb8ed859f7e81"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 128x128x32_1x1x1_cooperative_narrow_wgmma`：atom为 `cute::SM90_64x64x8_F32TF32TF32_SS_TN<>{}`，线程布局为 `Layout<Shape<_2`，排列为 `_1`，`_1>>{}`。 [sm90_gemm_f32_f32_f32_tensor_op_f32.cu 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L189)

<a id="args-2f8d7c127743c1"></a> `SVGColorFn`：atom为 `mma_atom`。 [print_svg.hpp 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_svg.hpp#L233)

<a id="args-1f381503f340d8"></a> `SharedMemoryPlan`：atom为 `GMMA::MMA_64x256x16_F32BF16BF16_RS<GMMA::Major::K`，线程布局为 `GMMA::Major::MN>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 89 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L89)

<a id="args-e4f16d824555e5"></a> `SharedMemoryPlan`：atom为 `GMMA::MMA_64x256x16_F32BF16BF16_SS<GMMA::Major::K`，线程布局为 `GMMA::Major::MN>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 94 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L94)

<a id="args-9a7c84490de9fc"></a> `SharedMemoryPlan`：atom为 `GMMA::MMA_64x64x16_F32BF16BF16_SS<GMMA::Major::K`，线程布局为 `GMMA::Major::K>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 84 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L84)

<a id="args-5f675c11555283"></a> `TikzColorFn`：atom为 `mma_atom`。 [print_latex.hpp 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L305)

<a id="args-4215f8789503e9"></a> `TmaParams`：atom为 `GMMA::MMA_64x256x16_F32BF16BF16_RS<GMMA::Major::K`，线程布局为 `GMMA::Major::MN>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 123 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L123)

<a id="args-f253595b1e5cc3"></a> `TmaParams`：atom为 `GMMA::MMA_64x256x16_F32BF16BF16_SS<GMMA::Major::K`，线程布局为 `GMMA::Major::MN>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 128 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L128)

<a id="args-4127ec3597391f"></a> `TmaParams`：atom为 `GMMA::MMA_64x64x16_F32BF16BF16_RS<GMMA::Major::K`，线程布局为 `GMMA::Major::K>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 118 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L118)

<a id="args-3625377c7bd02f"></a> `TmaParams`：atom为 `GMMA::MMA_64x64x16_F32BF16BF16_SS<GMMA::Major::K`，线程布局为 `GMMA::Major::K>{}`，排列为 `Layout<Shape<_1`，`_1`，`_1>>{}`。 [config.h 第 113 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L113)

<a id="args-f4f1f27664f229"></a> `Traits`：atom为 `GMMA::rs_op_selector<InputT`，线程布局为 `InputT`，排列为 `float`，`Shape<Int<BLOCK_SIZE_M>`，`Int<HEAD_DIM_V/2>`，`Int<PAGE_BLOCK_SIZE>>`，`GMMA::Major::K`，`GMMA::Major::MN>()`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [traits.h 第 36 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L36)

<a id="args-6aff1a8b57d822"></a> `Traits`：atom为 `GMMA::rs_op_selector<InputT`，线程布局为 `InputT`，排列为 `float`，`Shape<Int<BLOCK_SIZE_M>`，`Int<PAGE_BLOCK_SIZE>`，`Int<HEAD_DIM_K>>`，`GMMA::Major::K`，`GMMA::Major::K>()`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [traits.h 第 31 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L31)

<a id="args-17254cdd6bc192"></a> `Traits`：atom为 `GMMA::ss_op_selector<InputT`，线程布局为 `InputT`，排列为 `float`，`Shape<Int<BLOCK_SIZE_M>`，`Int<HEAD_DIM_V/2>`，`Int<PAGE_BLOCK_SIZE>>`，`GMMA::Major::K`，`GMMA::Major::MN>()`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [traits.h 第 41 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L41)

<a id="args-4cc336e4fe7fbc"></a> `Traits`：atom为 `GMMA::ss_op_selector<InputT`，线程布局为 `InputT`，排列为 `float`，`Shape<Int<BLOCK_SIZE_M>`，`Int<PAGE_BLOCK_SIZE>`，`Int<HEAD_DIM_K>>`，`GMMA::Major::K`，`GMMA::Major::K>()`，`Layout<Shape<_1`，`_1`，`_1>>{}`。 [traits.h 第 26 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L26)

<a id="args-4b6f421da2081a"></a> `WarpShape_MNK`：atom为 `MMA_Atom<SM100_2x1x1_F32F32F32F32>{}`，线程布局为 `Layout<Shape < Shape <_2`，排列为 `_4`，`Int<WarpShape_M>>`，`Shape <_2`，`_2`，`Int<WarpShape_N>>`，`_1>`，`Stride< Stride<_1`，`_8`，`Int<WarpStride_M>>`，`Stride<_2`，`_4`，`Int<WarpStride_N>>`，`_1>>{}`，`Tile< PermutationA`，`PermutationB`，`Underscore>{}`。 [sm100_simt_builder.inl 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L86)

<a id="args-74409d4f37b368"></a> `has_decay`：atom为 `MMA_Atom<MMA_Traits<MMA_prop::AtomK16>>{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`。 [kernel_checkpointing_ssu_common.cuh 第 890 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L890)

<a id="args-6ef25f670a5289"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：atom为 `MMA_Atom<MMA_Traits<SM80_16x8x16_F32F16F16F32_TN>>{}`，线程布局为 `make_layout(Shape<Int<k_warp_rows>, _1, _1>{}, LayoutRight{})`。 [decode_mla_cute_sm80.cuh 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L238)

<a id="args-46ae010e5ce119"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：atom为 `MMA_Atom<MMA_Traits<SM80_16x8x8_F32F16F16F32_TN>>{}`，线程布局为 `make_layout(Shape<Int<k_warp_rows>, Int<k_warp_cols>, _1>{}, LayoutRight{})`。 [decode_mla_cute_sm80.cuh 第 286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L286)

[返回make_tiled_mma 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
