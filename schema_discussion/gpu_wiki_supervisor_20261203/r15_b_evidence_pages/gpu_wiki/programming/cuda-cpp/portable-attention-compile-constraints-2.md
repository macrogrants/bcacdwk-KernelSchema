# PORTABLE attention · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## cuda_types · `::get`

<a id="gate-8c3e80058599b961"></a> `I` 必须小于 `3`。 [cutlass@71275920 第 55 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/cuda_types.hpp#L55)

<a id="gate-77f6114b526ca3eb"></a> `I` 必须小于 `3`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/cuda_types.hpp#L74)

<a id="gate-ebf0ff0410c21ffa"></a> `I` 必须小于 `3`。 [cutlass@71275920 第 93 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/cuda_types.hpp#L93)

<a id="gate-b9cd584d64722fd1"></a> `I` 必须小于 `3`。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/cuda_types.hpp#L127)

<a id="gate-daa705018bed2675"></a> `I` 必须小于 `3`。 [cutlass@71275920 第 143 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/cuda_types.hpp#L143)

<a id="gate-42acbe5c95e70309"></a> `I` 必须小于 `3`。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/cuda_types.hpp#L159)

## debug · `::print_type`

<a id="gate-1b59ea8bbb933244"></a> `sizeof...(T)` 必须小于 `0`。 [cutlass@71275920 第 104 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/debug.hpp#L104)

<a id="gate-253d9ee90d6009b4"></a> `sizeof...(T)` 必须小于 `0`。 [cutlass@71275920 第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/debug.hpp#L110)

## decode · `::BatchDecodeWithPagedKVCacheDevice`

<a id="gate-a85ec7245f51b5be"></a> 当 `编译分支 FLASHINFER_DECODE_CUH_` 生效时，`num_stages_smem` 最大为 `bdx`。 [flashinfer@0cb2bc9b 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L479)

## decode · `::BatchDecodeWithPagedKVCacheDispatched`

<a id="gate-2c1f305009d99dfc"></a> 当 `编译分支 FLASHINFER_DECODE_CUH_` 生效时，`bdx` 最大为 `32`。 [flashinfer@0cb2bc9b 第 757 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L757)

## decode · `::BatchDecodeWithPagedKVCacheKernelMLA`

<a id="gate-a0d92727859c5a3c"></a> 当 `编译分支 FLASHINFER_DECODE_CUH_` 生效时，`num_stages_smem` 最大为 `bdx`。 [flashinfer@0cb2bc9b 第 993 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L993)

## decode · `::SingleDecodeWithKVCacheDispatched`

<a id="gate-a4381bf165513d2b"></a> 当 `编译分支 FLASHINFER_DECODE_CUH_` 生效时，`bdx` 最大为 `32U`。 [flashinfer@0cb2bc9b 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L672)

## depthwise_fprop_pipelined · `DepthwiseFpropPipelined::operator()`

<a id="gate-27053b1fcb3cc3eb"></a> `Base::kStages` 必须等于 `2`。 [cutlass@71275920 第 137 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L137)

## direct_convolution · `DirectConvolution`

<a id="gate-e6faa0f72d1ce926"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@71275920 第 271 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/kernel/direct_convolution.h#L271)

## dispatch_policy · `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`

<a id="gate-f24ad6d88f94227a"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@71275920 第 129 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/dispatch_policy.hpp#L129)

## dispatch_policy · `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`

<a id="gate-2031e5881fb0c965"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/dispatch_policy.hpp#L80)

## dropout · `Dropout::apply_dropout`

<a id="gate-25a7cdbbf18c9aae"></a> `decltype(tensor 的 mode 2 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/dropout.h#L35)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator`

<a id="gate-d710a6de48ca83f9"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 934 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L934)

<a id="gate-4b5594ba66868c91"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 1136 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1136)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-5d657b445e644edb"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 480 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L480)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-6bbec9b1433eddb3"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L152)

## ell_predicated_tile_iterator · `EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`

<a id="gate-475376c67a92e224"></a> 以下任选一项：（`AdvanceRank` 必须等于 `0`）；（`AdvanceRank` 必须等于 `1`）。 [cutlass@71275920 第 708 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L708)

## fast_math · `::Coord<Rank> CoordinateDecomposition`

<a id="gate-c956dde716b5e90b"></a> `Rank` 必须大于 `0`。 [cutlass@71275920 第 628 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/fast_math.h#L628)

<a id="gate-e4107c4f5d4d89b6"></a> `Rank` 必须大于 `0`。 [cutlass@71275920 第 650 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/fast_math.h#L650)

## fast_math · `::Coord<Rank> CoordinateDecompositionLittleEndian`

<a id="gate-858b70aea7920bc4"></a> `Rank` 必须大于 `0`。 [cutlass@71275920 第 671 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/fast_math.h#L671)

<a id="gate-c4b610f142e4fb60"></a> `Rank` 必须大于 `0`。 [cutlass@71275920 第 693 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/fast_math.h#L693)

## fast_math · `divide_assert`

<a id="gate-c12100467ce9c322"></a> `Dividend` 可被 `Divisor` 整除。 [cutlass@71275920 第 140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/fast_math.h#L140)

## filter_format_transformer · `ConvFilterFormatTransformer`

<a id="gate-4047d129a5fc8a3d"></a> 同时满足：（`AlignmentBytes` 必须大于 `0`）；（`AlignmentBytes % static_cast<int>(Element 的字节数)` 必须等于 `0`）。 [cutlass@71275920 第 72 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/filter_format_transformer.hpp#L72)

<a id="gate-da683bcebabf3c6e"></a> 以下任选一项：（`DstFormat` 必须等于 `FilterFormat::CTRSK`）；（`DstFormat` 必须等于 `FilterFormat::KTRSC`）。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/filter_format_transformer.hpp#L71)

<a id="gate-2576a7acee727a37"></a> `SrcFormat` 必须等于 `FilterFormat::CKTRS`。 [cutlass@71275920 第 70 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/filter_format_transformer.hpp#L70)

## flash_attn_cute · `::flash_attn_cute_kernel`

<a id="gate-bab81e60a2fdf76c"></a> `tiled_mma.get_layoutA_TV()` 必须等于 `tiled_mma.get_layoutC_TV()`。 [LeetCUDA@a7d8838d 第 373 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L373)

## flash_attn_cute · `FlashAttnConfig`

<a id="gate-b433b8da66ccd1a0"></a> 同时满足：（`16 * NWarpsPerSM` 最大为 `BlockQO`）；（`16` 最大为 `BlockKV`）；（`16` 最大为 `HeadDim`）。 [LeetCUDA@a7d8838d 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L77)

<a id="gate-89b683eeb7f24423"></a> `Int<NumThreads / GmemThreadsPerRow>::value` 最大为 `BlockQO`。 [LeetCUDA@a7d8838d 第 51 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L51)

<a id="gate-3bd0efaa8f376c10"></a> 同时满足：（`size(TiledMMA{})` 必须等于 `NumThreads`）；（`size(TiledMMA{})` 必须等于 `size(TiledCopyQKVO{})`）。 [LeetCUDA@a7d8838d 第 82 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L82)

<a id="gate-7e433a2a387e1eeb"></a> 以下任选一项：（`T`、`half_t` 必须满足“类型相同”）；（`T`、`bfloat16_t` 必须满足“类型相同”）。 [LeetCUDA@a7d8838d 第 65 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L65)

## flash_bwd_kernel · `::compute_dq_dk_dv_1colblock`

<a id="gate-35e592e47002dbd0"></a> 当 `条件分支 (Is_dropout)` 生效时，`MMA_N_SdP` 可被 `2` 整除。 [flash-attention@6f644f9e 第 541 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L541)

<a id="gate-7f47471a6afe40e0"></a> `decltype(taccScS 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 404 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L404)

<a id="gate-b06ac01959aed3cb"></a> 当 `条件分支 (!Is_last)，条件分支 (!Seq_parallel)，前项的 else 分支` 生效时，`size(acc_dq)` 必须等于 `size(tdQgdQaccum)`。 [flash-attention@6f644f9e 第 676 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L676)

<a id="gate-e9463d88383c0558"></a> `acc_dp 的 mode 0 长度` 必须等于 `acc_s 的 mode 0 长度`。 [flash-attention@6f644f9e 第 561 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L561)

<a id="gate-a891cb6f2155aa39"></a> `acc_dp 的 mode 1 长度` 必须等于 `acc_s 的 mode 1 长度`。 [flash-attention@6f644f9e 第 562 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L562)

<a id="gate-d7176af5cfb13cbd"></a> 当 `条件分支 (Kernel_traits::Is_V_in_regs)` 生效时，`tdPsV 的 mode 1 长度` 必须等于 `tdPrV_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 444 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L444)

<a id="gate-7082332480e8109b"></a> `acc_dp 的 mode 2 长度` 必须等于 `acc_s 的 mode 2 长度`。 [flash-attention@6f644f9e 第 563 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L563)

## flash_bwd_preprocess_kernel · `::convert_dKV`

<a id="gate-e98f35acab911cd7"></a> `size(acc_dk)` 必须等于 `size(tdKgdKaccum)`。 [flash-attention@6f644f9e 第 341 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L341)

<a id="gate-aff4a2fcd5a0dee4"></a> `size(acc_dv)` 必须等于 `size(tdVgdVaccum)`。 [flash-attention@6f644f9e 第 342 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L342)

## flash_bwd_preprocess_kernel · `::convert_dQ`

<a id="gate-c99f7b50e2860ee7"></a> `size(acc_dq)` 必须等于 `size(tdQgdQaccum)`。 [flash-attention@6f644f9e 第 239 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L239)

## flash_bwd_preprocess_kernel · `::dot_do_o`

<a id="gate-e65689e33d2ca9d8"></a> `Layout0::rank` 必须等于 `3`。 [flash-attention@6f644f9e 第 27 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L27)

<a id="gate-325840df68314f6d"></a> `Layout1::rank` 必须等于 `1`。 [flash-attention@6f644f9e 第 28 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L28)

<a id="gate-3f6c94888bb7d95c"></a> `do_.layout()` 必须等于 `o.layout()`。 [flash-attention@6f644f9e 第 29 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L29)

## flash_fwd_kernel · `::combine_attn_seqk_parallel`

<a id="gate-edc8287dad87df34"></a> 以下任选一项：（`kBlockM` 必须等于 `4`）；（`kBlockM` 必须等于 `8`）；（`kBlockM` 必须等于 `16`）；（`kBlockM` 必须等于 `32`）。 [flash-attention@6f644f9e 第 1120 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1120)

<a id="gate-f2bcc79764ecd0d8"></a> `kMaxSplits` 最大为 `128`。 [flash-attention@6f644f9e 第 1119 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1119)

<a id="gate-b305a45fcab9b969"></a> `kNLsePerThread * kRowsPerLoadTranspose` 最大为 `kMaxSplits`。 [flash-attention@6f644f9e 第 1174 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1174)

<a id="gate-34d71a8f55152631"></a> `kNThreads` 必须等于 `128`。 [flash-attention@6f644f9e 第 1121 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1121)

<a id="gate-e8f2791288f8eb38"></a> `kRowsPerLoadTranspose` 最大为 `32`。 [flash-attention@6f644f9e 第 1173 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1173)

## flash_fwd_kernel · `::compute_attn_1rowblock`

<a id="gate-89870549b3663cfb"></a> `decltype(taccOcO 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 469 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L469)

<a id="gate-0b5ab20591aa486c"></a> `size(lse)` 必须等于 `size(taccOcO_row)`。 [flash-attention@6f644f9e 第 472 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L472)

<a id="gate-189f339877b39c2a"></a> 当 `条件分支 (Kernel_traits::Share_Q_K_smem)` 生效时，`tSsQ 的 mode 1 长度` 必须等于 `tSrQ_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L262)

<a id="gate-a4526ea980aa6eca"></a> 当 `条件分支 (Kernel_traits::Is_Q_in_regs && !Kernel_traits::Share_Q_K_smem)` 生效时，`tSsQ 的 mode 1 长度` 必须等于 `tSrQ_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L279)

## flash_fwd_kernel · `::compute_attn_1rowblock_splitkv`

<a id="gate-830809f66aa94c2e"></a> `decltype(taccOcO 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 1046 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1046)

<a id="gate-3568f2ac5cde3d1a"></a> `size(lse)` 必须等于 `size(taccOcO_row)`。 [flash-attention@6f644f9e 第 1049 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1049)

## flash_fwd_launch_template · `::DEFINE_FLASH_FORWARD_KERNEL`

<a id="gate-99463174cecf3bad"></a> `Log_max_splits` 最小为 `1`。 [flash-attention@6f644f9e 第 50 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L50)

<a id="gate-66af03d87b484220"></a> `Log_max_splits` 最小为 `1`。 [flash-attention@5301a359 第 50 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L50)

## flash_fwd_launch_template · `::run_flash_splitkv_fwd`

<a id="gate-e4807b86e01c0a50"></a> `Kernel_traits::Is_Q_in_regs` 必须为假。 [flash-attention@6f644f9e 第 103 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L103)

<a id="gate-7bbf452581832376"></a> `Kernel_traits::Is_Q_in_regs` 必须为假。 [flash-attention@5301a359 第 103 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L103)

<a id="gate-be805b4dbc878af6"></a> `Kernel_traits::Share_Q_K_smem` 必须为假。 [flash-attention@6f644f9e 第 104 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L104)

<a id="gate-3bab406a752ec0c3"></a> `Kernel_traits::Share_Q_K_smem` 必须为假。 [flash-attention@5301a359 第 104 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L104)

## float8 · `mx_float8_t`

<a id="gate-45715d5c37d618b5"></a> 以下任选一项：（`F8Type`、`cutlass::float_e5m2_t` 必须满足“类型相同”）；（`F8Type`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`F8Type`、`type_erased_dynamic_float8_t` 必须满足“类型相同”）。 [cutlass@71275920 第 1307 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float8.h#L1307)

## float_subbyte · `mx_float4_t`

<a id="gate-41cff985292f5a7a"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@71275920 第 496 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L496)

## float_subbyte · `mx_float6_t`

<a id="gate-98ac6ef78a4d9f50"></a> 以下任选一项：（`F6Type`、`cutlass::float_e2m3_t` 必须满足“类型相同”）；（`F6Type`、`cutlass::float_e3m2_t` 必须满足“类型相同”）；（`F6Type`、`type_erased_dynamic_float6_t` 必须满足“类型相同”）。 [cutlass@71275920 第 483 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L483)

## float_subbyte · `nv_float4_t`

<a id="gate-b749f8d32dcbf2d0"></a> 以下任选一项：（`F4Type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`F4Type`、`type_erased_dynamic_float4_t` 必须满足“类型相同”）。 [cutlass@71275920 第 508 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L508)

## fmhaKernels · `alternate(ifdef TLLM_GEN_FMHA_CUBIN_PATH) else`

<a id="gate-eb2a5f83097520df"></a> 当 `编译分支 TLLM_GEN_FMHA_CUBIN_PATH，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 43 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L43)

## fmhaKernels · `alternate(ifdef TLLM_GEN_FMHA_METAINFO_HASH) else`

<a id="gate-6bf5043129ccfa74"></a> 当 `编译分支 TLLM_GEN_FMHA_METAINFO_HASH，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L49)

## fmhaReduction · `::fmhaReductionKernel`

<a id="gate-4c1c7ad3a4db9365"></a> `(HeadDimPerCta * NumBytesPerPartialElt)` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L141)

<a id="gate-20acd7dd4cafb6c7"></a> `NumBytePerSlice` 可被 `NumBytesPerHeadDim` 整除。 [flashinfer@0cb2bc9b 第 149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L149)

<a id="gate-45b31bc05fa6637a"></a> `NumBytesPerPartialElt` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fmhaReduction.cu#L135)

## fmha_grouped · `FMHAGrouped::iterative_softmax`

<a id="gate-295435e563f0f785"></a> `kQueriesPerBlock` 可被 `kNumWarpsPerBlock` 整除。 [cutlass@e8ecfad7 第 903 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L903)

<a id="gate-d78bd0535e86954f"></a> `kQueriesPerBlock` 可被 `kNumWarpsPerBlock` 整除。 [cutlass@71275920 第 903 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/41_fused_multi_head_attention/fmha_grouped.h#L903)

## functional · `::TEST`

<a id="gate-792210f400cfb3e0"></a> `Functional / maximum_half_host_propagate_NaN`。 `decltype(result)`、`cutlass::half_t` 必须满足“类型相同”。 [cutlass@71275920 第 525 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/functional.cu#L525)

<a id="gate-7714bd85b804663d"></a> `Functional / maximum_half_host_dont_propagate_NaN`。 `decltype(result)`、`cutlass::half_t` 必须满足“类型相同”。 [cutlass@71275920 第 538 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/functional.cu#L538)

## fused_dense_cuda · `::gemm_bgradb_lt`

<a id="gate-c24d774334275bdb"></a> 当 `编译分支 defined(CUBLAS_VERSION) && CUBLAS_VERSION >= 11600` 生效时，以下任选一项：（`Dtype`、`at::Half` 必须满足“类型相同”）；（`Dtype`、`at::BFloat16` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 292 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense_cuda.cu#L292)

## fused_dense_cuda · `::gemm_bias_act_lt`

<a id="gate-2aa8417d5713131d"></a> 当 `编译分支 defined(CUBLAS_VERSION) && CUBLAS_VERSION >= 11600` 生效时，以下任选一项：（`Dtype`、`at::Half` 必须满足“类型相同”）；（`Dtype`、`at::BFloat16` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 117 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense_cuda.cu#L117)

## fused_dense_cuda · `::gemm_dact_bgradb_lt`

<a id="gate-87dba9aa58e7963c"></a> 当 `编译分支 defined(CUBLAS_VERSION) && CUBLAS_VERSION >= 11600` 生效时，以下任选一项：（`Dtype`、`at::Half` 必须满足“类型相同”）；（`Dtype`、`at::BFloat16` 必须满足“类型相同”）。 [flash-attention@6f644f9e 第 445 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense_cuda.cu#L445)

## gett · `::Gemm3x`

<a id="gate-8db14e9a6da28cbe"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@71275920 第 844 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L844)

<a id="gate-2b29d350a90df247"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@71275920 第 845 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L845)

<a id="gate-eabaecfd7ca43129"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@71275920 第 843 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L843)

## gett · `::gett`

<a id="gate-7e1a8eb71945f4eb"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 129 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gett.hpp#L129)

## gett · `::gett_epilogue`

<a id="gate-6517bfe47eda684f"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@71275920 第 617 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L617)

<a id="gate-acaaa5341dfa5905"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@71275920 第 618 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L618)

## gett · `::gett_kernel`

<a id="gate-34646a3ee37eb931"></a> `ATensor::rank` 必须等于 `3`。 [cutlass@71275920 第 60 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gett.hpp#L60)

<a id="gate-21ed6ab1288ea79c"></a> `BTensor::rank` 必须等于 `3`。 [cutlass@71275920 第 61 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gett.hpp#L61)

<a id="gate-fc0eb7478c5b569a"></a> `CTensor::rank` 必须等于 `3`。 [cutlass@71275920 第 62 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gett.hpp#L62)

<a id="gate-5ef821971ebdfcd2"></a> `DTensor::rank` 必须等于 `3`。 [cutlass@71275920 第 59 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gett.hpp#L59)

## gett · `::gett_mainloop`

<a id="gate-2f42806ff03a4597"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@71275920 第 525 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L525)

<a id="gate-67f7edaabc9a583e"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@71275920 第 526 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gett.hpp#L526)

## int_tuple · `::ceil_div`

<a id="gate-2f66566c81588dd9"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@71275920 第 330 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L330)

## int_tuple · `::decltype(auto) get`

<a id="gate-8193ed52300fc6cc"></a> `I` 必须等于 `0`。 [cutlass@71275920 第 56 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L56)

## int_tuple · `::fill_int_tuple_from`

<a id="gate-7cbbadb8c9a71c0f"></a> 当 `条件分支 (is_static<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支，条件分支 (is_tuple<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支` 生效时，`tuple_size<remove_cvref_t<decltype(init)>>::value` 必须大于 `0`。 [cutlass@71275920 第 673 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L673)

## int_tuple · `::inner_product`

<a id="gate-e66f60025f9a8a99"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@71275920 第 309 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L309)

## int_tuple · `::make_int_tuple`

<a id="gate-21b667ef05147dc5"></a> `N` 必须大于 `0`。 [cutlass@71275920 第 645 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L645)

## int_tuple · `::round_up`

<a id="gate-2edd729db1218899"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@71275920 第 361 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L361)

## int_tuple · `::shape_div`

<a id="gate-53d0f0d77e6e3253"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，前项的 else 分支，条件分支 (is_tuple<IntTupleB>::value)，前项的 else 分支，条件分支 (is_static<IntTupleA>::value and is_static<IntTupleB>::value)` 生效时，以下任选一项：（`(IntTupleA::value % IntTupleB::value)` 必须等于 `0`）；（`(IntTupleB::value % IntTupleA::value)` 必须等于 `0`）。 [cutlass@71275920 第 408 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L408)

<a id="gate-c9e9f1b4c45eee26"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@71275920 第 390 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L390)

## int_tuple · `::test_evenly_divides`

<a id="gate-1c7ef75482eace2f"></a> 当 `条件分支 (is_static<A>::value && is_static<B>::value)` 生效时，`decltype(result)` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 92 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/int_tuple.cpp#L92)

<a id="gate-997696dbd2912d23"></a> 当 `条件分支 (is_constant<true, decltype(result)>::value)` 生效时，`size(a)` 必须等于 `size(logical_divide(make_layout(shape(a)), b))`。 [cutlass@71275920 第 96 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/int_tuple.cpp#L96)

## int_tuple · `Sort<seq<Vs...>, seq<Is...>>`

<a id="gate-b1b6b11cc93e5098"></a> `sizeof...(Vs)` 必须等于 `sizeof...(Is)`。 [cutlass@71275920 第 602 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L602)

## int_tuple · `SortByKey<seq<Ks...>, seq<Vs...>, seq<Is...>>`

<a id="gate-70002f846b319637"></a> `sizeof...(Ks)` 必须等于 `sizeof...(Is)`。 [cutlass@71275920 第 619 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L619)

<a id="gate-320cca3ff0e25b18"></a> `sizeof...(Ks)` 必须等于 `sizeof...(Vs)`。 [cutlass@71275920 第 618 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/int_tuple.hpp#L618)

## integer_sequence · `::tuple_element_t<I, integer_sequence<T, Ints...>> get`

<a id="gate-9a6805f03b0b169d"></a> `I` 必须小于 `sizeof...(Ints)`。 [cutlass@71275920 第 172 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/integer_sequence.hpp#L172)

## integral_constant · `::safe_div`

<a id="gate-689825d1d815596d"></a> `t` 可被 `u` 整除。 [cutlass@71275920 第 397 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/integral_constant.hpp#L397)

## integral_ratio · `::log_2`

<a id="gate-ec71700299397adb"></a> `R<a,b>::den` 必须大于 `0`。 [cutlass@71275920 第 286 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/integral_ratio.hpp#L286)

<a id="gate-7ca12f85cdd67059"></a> `R<a,b>::num` 必须大于 `0`。 [cutlass@71275920 第 285 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/integral_ratio.hpp#L285)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
