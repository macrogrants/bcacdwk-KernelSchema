# PORTABLE attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-a912167bef742c"></a> **`::CUTLASS_HOST_DEVICE PredicatedTileAccessIteratorResidualLast`**。

<a id="type-a912167bef742c-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L108)

<a id="type-a912167bef742c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L116)

<a id="type-a912167bef742c-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L914)

<a id="type-f1450acd95f26f"></a> **`::combine_attn_seqk_parallel`**。

<a id="type-f1450acd95f26f-8501ab"></a> `GmemLayoutAtomOaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM>, Int<kBlockN>>, Stride<Int<kBlockN>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1223)

<a id="type-f1450acd95f26f-bb56c0"></a> 全局搬运的 tile 映射 `GmemTiledCopyOaccum` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, GmemLayoutAtomOaccum{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1224)

<a id="type-2d373f04bda86e"></a> **`::compute_attn_1rowblock_splitkv`**。

<a id="type-2d373f04bda86e-37ea88"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `std::conditional_t< !Split, typename Kernel_traits::GmemTiledCopyO, typename Kernel_traits::GmemTiledCopyOaccum >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L516)

<a id="type-2d373f04bda86e-5d9804"></a> 元素或操作数表示 `ElementO` 在此特化采用 `std::conditional_t<!Split, Element, ElementAccum>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L521)

<a id="type-2d373f04bda86e-6591a4"></a> 拷贝操作或分片 `SmemTiledCopyO` 在此特化采用 `std::conditional_t< !Split, typename Kernel_traits::SmemCopyAtomO, typename Kernel_traits::SmemCopyAtomOaccum >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1002)

<a id="type-13d44338d9ca74"></a> **`::compute_dq_dk_dv_1colblock`**。

<a id="type-13d44338d9ca74-80ec3d"></a> 全局搬运的 tile 映射 `GmemTiledCopydO` 在此特化采用 `std::conditional_t< Is_first, typename Kernel_traits::GmemTiledCopydO, typename Kernel_traits::GmemTiledCopyQKV >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L181)

<a id="type-13d44338d9ca74-4e3470"></a> 全局内存映射 `GmemLayoutAtomdQaccum` 在此特化采用 `std::conditional_t< !Seq_parallel, typename Kernel_traits::GmemTiledCopydQaccum, typename Kernel_traits::GmemTiledCopydQaccumAtomicAdd >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L190)

<a id="type-2d37f3bb93d900"></a> **`::compute_memory_reordering_atom`**。

<a id="type-2d37f3bb93d900-ae6868"></a> 矩阵乘加路径 `MmaAtom` 在此特化采用 `decltype(SM90::GMMA::rs_op_selector<ElementMma, ElementMma, float, Shape<_64,_16,_32>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L361)

<a id="type-2d37f3bb93d900-a73883"></a> 矩阵乘加路径 `MmaTraits` 在此特化采用 `MMA_Traits<MmaAtom>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L362)

<a id="type-fb2abca07a2566"></a> **`::flash_attn_cute_kernel`**。

<a id="type-fb2abca07a2566-a56550"></a> 拷贝操作或分片 `TiledCopy` 随 `FlashAttnConfig_` 的关联类型 `TiledCopyQKVO` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L100)

<a id="type-ef27a49accedd4"></a> **`::launch_`**。

<a id="type-ef27a49accedd4-ff56ca"></a> 最终 kernel 类型 `Kernel_traits` 在此特化采用 `Kernel_traits<weight_t, input_t, residual_t, output_t, compute_t, index_t, HIDDEN_SIZE, CTAS_PER_ROW, WARPS_M, WARPS_N, BYTES_PER_LDG_MAIN >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L463)

<a id="type-ef27a49accedd4-0d90d8"></a> 最终 kernel 类型 `Kernel_traits_f` 在此特化采用 `layer_norm::Kernel_traits_finalize<HIDDEN_SIZE, weight_t, input_t, residual_t, output_t, compute_t, index_t, HasColscaleConst, 32 * 32, BYTES_PER_LDG_FINAL>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L517)

<a id="type-bf20678ca4bf18"></a> **`::launch_`**。

<a id="type-bf20678ca4bf18-12005d"></a> 最终 kernel 类型 `Kernel_traits` 在此特化采用 `Kernel_traits<weight_t, input_t, residual_t, output_t, compute_t, index_t, HIDDEN_SIZE, CTAS_PER_ROW, WARPS_M, WARPS_N, BYTES_PER_LDG >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_fwd_kernels.cuh#L214)

<a id="type-072802c5a47891"></a> **`::launch_multi_stage_with_kvcache_dim128`**。

<a id="type-072802c5a47891-2436e6"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_with_kvcache_dim128.cu#L49)

<a id="type-072802c5a47891-2b7b40"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::MN>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_with_kvcache_dim128.cu#L50)

<a id="type-9347752a4ce396"></a> **`::launch_parallel_residual_`**。

<a id="type-9347752a4ce396-12005d"></a> 最终 kernel 类型 `Kernel_traits` 在此特化采用 `Kernel_traits<weight_t, input_t, residual_t, output_t, compute_t, index_t, HIDDEN_SIZE, CTAS_PER_ROW, WARPS_M, WARPS_N, BYTES_PER_LDG >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_fwd_kernels.cuh#L226)

<a id="type-52a040c0613015"></a> **`::launch_parallel_residual_`**。

<a id="type-52a040c0613015-ff56ca"></a> 最终 kernel 类型 `Kernel_traits` 在此特化采用 `Kernel_traits<weight_t, input_t, residual_t, output_t, compute_t, index_t, HIDDEN_SIZE, CTAS_PER_ROW, WARPS_M, WARPS_N, BYTES_PER_LDG_MAIN >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L469)

<a id="type-52a040c0613015-fe00bf"></a> 最终 kernel 类型 `Kernel_traits_f` 在此特化采用 `layer_norm::Kernel_traits_finalize<HIDDEN_SIZE, weight_t, input_t, residual_t, output_t, compute_t, index_t, /*HasColscaleConst=*/false, 32 * 32, BYTES_PER_LDG_FINAL>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_parallel_residual_bwd_kernels.cuh#L521)

<a id="type-a2e3e9f305f27f"></a> **`::launch_warp_spec_with_kvcache_blocksparse_qkpertoken_perhead_vperhead_fp8_dim128`**。

<a id="type-a2e3e9f305f27f-6acc98"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x32_F32E4M3E4M3_SS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L152)

<a id="type-a2e3e9f305f27f-517fe2"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x32_F32E4M3E4M3_RS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L153)

<a id="type-26fed1b869ab55"></a> **`::launch_warp_spec_with_kvcache_blocksparse_qpertoken_perhead_kvpertensor_fp8_dim128`**。

<a id="type-26fed1b869ab55-6acc98"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x32_F32E4M3E4M3_SS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L53)

<a id="type-26fed1b869ab55-517fe2"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x32_F32E4M3E4M3_RS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_blocksparse_fp8_dim128.cu#L54)

<a id="type-a622a4a7d5edf6"></a> **`::launch_warp_spec_with_kvcache_dim128`**。

<a id="type-a622a4a7d5edf6-2436e6"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_dim128.cu#L49)

<a id="type-a622a4a7d5edf6-2b7b40"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::MN>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_dim128.cu#L50)

<a id="type-d5d5e11a474b28"></a> **`::launch_warp_spec_with_kvcache_qkpertoken_perhead_vperhead_fp8_dim128`**。

<a id="type-d5d5e11a474b28-6acc98"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x32_F32E4M3E4M3_SS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L148)

<a id="type-d5d5e11a474b28-517fe2"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x32_F32E4M3E4M3_RS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L149)

<a id="type-a2b59a5b54413e"></a> **`::launch_warp_spec_with_kvcache_qpertoken_perhead_kvpertensor_fp8_dim128`**。

<a id="type-a2b59a5b54413e-6acc98"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x32_F32E4M3E4M3_SS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L53)

<a id="type-a2b59a5b54413e-517fe2"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x32_F32E4M3E4M3_RS_TN<>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_with_kvcache_fp8_dim128.cu#L54)

<a id="type-a8055c33eadf08"></a> **`::load`**。

<a id="type-a8055c33eadf08-b64940"></a> 坐标到存储偏移的映射 `LoadLayout` 在此特化采用 `typename platform:: conditional<kTranspose, layout::ColumnMajor, layout::RowMajor>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L255)

<a id="type-dc95f3ad1580e1"></a> **`::multi_stage_dim128_async`**。

<a id="type-dc95f3ad1580e1-2436e6"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_dim128.cu#L46)

<a id="type-dc95f3ad1580e1-2b7b40"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::MN>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_dim128.cu#L47)

<a id="type-e3e45322394417"></a> **`::reorder_tensor`**。

<a id="type-e3e45322394417-a55df4"></a> `TileShape` 的形状在该实例绑定为 16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L434)

<a id="type-4f849768528537"></a> **`::runKernel`**。

<a id="type-4f849768528537-9c946e"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `typename DefaultKernel<Arch, Element, kMaxK>::Kernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L158)

<a id="type-aa7fe9e8387461"></a> **`::run_grouped`**。

<a id="type-aa7fe9e8387461-da1038"></a> 最终 kernel 类型 `AttentionKernel` 在此特化采用 `typename gemm::kernel::DefaultFMHAGrouped< half_t, arch::Sm80, true, kQueriesPerBlock, kKeysPerBlock, kMaxK, GroupScheduleMode_ >::FMHAKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L1068)

<a id="type-23559108842c44"></a> **`::warp_spec_dim128_async`**。

<a id="type-23559108842c44-2436e6"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `SM90_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_dim128.cu#L46)

<a id="type-23559108842c44-2b7b40"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `SM90_64x128x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::MN>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/warp_spec_dim128.cu#L47)

<a id="type-f3fd53ec232280"></a> **`ArithmeticTupleIterator`**。

<a id="type-f3fd53ec232280-390ca2"></a> 元素表示 `element_type` 在此特化采用 `ArithTuple`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/numeric/arithmetic_tuple.hpp#L186)

<a id="type-20f44ac794dd51"></a> **`AttentionKVCachePrefillConfig`**。

<a id="type-20f44ac794dd51-5f6e05"></a> 坐标到存储偏移的映射 `SLayoutQAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleQ, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L112)

<a id="type-20f44ac794dd51-d092e7"></a> 坐标到存储偏移的映射 `SLayoutKAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleK, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L113)

<a id="type-20f44ac794dd51-6cd01c"></a> 坐标到存储偏移的映射 `SLayoutVAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleV, Tin, false>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L114)

<a id="type-20f44ac794dd51-963af2"></a> 坐标到存储偏移的映射 `SLayoutYAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleY, Tout>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L115)

<a id="type-20f44ac794dd51-1699b0"></a> 坐标到存储偏移的映射 `SLayoutQ` 在此特化采用 `decltype(tile_to_shape(SLayoutQAtom{}, make_shape(Int<kTileM>{}, Int<kTileK>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L117)

<a id="type-20f44ac794dd51-36dc70"></a> 坐标到存储偏移的映射 `SLayoutK` 在此特化采用 `decltype(tile_to_shape(SLayoutKAtom{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L119)

<a id="type-20f44ac794dd51-9f2968"></a> 坐标到存储偏移的映射 `SLayoutV` 在此特化采用 `decltype(tile_to_shape(SLayoutVAtom{}, make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L121)

<a id="type-20f44ac794dd51-182e74"></a> 坐标到存储偏移的映射 `SLayoutY` 在此特化采用 `decltype(tile_to_shape(SLayoutYAtom{}, make_shape(Int<kTileM>{}, Int<kTileV>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L123)

<a id="type-20f44ac794dd51-182157"></a> 坐标到存储偏移的映射 `WarpgroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<kWarpgroupM_>{}, Int<kWarpgroupN_>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L142)

<a id="type-20f44ac794dd51-0315ba"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(TiledMmaQKAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L144)

<a id="type-20f44ac794dd51-3a7ce8"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(make_tiled_mma(TiledMmaPVAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L145)

<a id="type-45493f20690831"></a> **`AttentionKVCachePrefillQKTokenVTensorFp8Config`**。

<a id="type-45493f20690831-5f6e05"></a> 坐标到存储偏移的映射 `SLayoutQAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleQ, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L238)

<a id="type-45493f20690831-d092e7"></a> 坐标到存储偏移的映射 `SLayoutKAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleK, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L239)

<a id="type-45493f20690831-6cd01c"></a> 坐标到存储偏移的映射 `SLayoutVAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleV, Tin, false>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L240)

<a id="type-45493f20690831-686c01"></a> 坐标到存储偏移的映射 `SLayoutVTAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleV, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L241)

<a id="type-45493f20690831-963af2"></a> 坐标到存储偏移的映射 `SLayoutYAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleY, Tout>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L242)

<a id="type-45493f20690831-1699b0"></a> 坐标到存储偏移的映射 `SLayoutQ` 在此特化采用 `decltype(tile_to_shape(SLayoutQAtom{}, make_shape(Int<kTileM>{}, Int<kTileK>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L244)

<a id="type-45493f20690831-36dc70"></a> 坐标到存储偏移的映射 `SLayoutK` 在此特化采用 `decltype(tile_to_shape(SLayoutKAtom{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L246)

<a id="type-45493f20690831-9f2968"></a> 坐标到存储偏移的映射 `SLayoutV` 在此特化采用 `decltype(tile_to_shape(SLayoutVAtom{}, make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L248)

<a id="type-45493f20690831-78b6be"></a> 坐标到存储偏移的映射 `SLayoutVT` 在此特化采用 `decltype(tile_to_shape( SLayoutVTAtom{}, make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage * kWarpgroupM>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L250)

<a id="type-45493f20690831-182e74"></a> 坐标到存储偏移的映射 `SLayoutY` 在此特化采用 `decltype(tile_to_shape(SLayoutYAtom{}, make_shape(Int<kTileM>{}, Int<kTileV>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L252)

<a id="type-45493f20690831-69aadf"></a> 坐标到存储偏移的映射 `SLayoutQS` 在此特化采用 `decltype(make_layout(make_shape(Int<kTileM>{}), make_stride(Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L254)

<a id="type-45493f20690831-a227a1"></a> 坐标到存储偏移的映射 `SLayoutKS` 在此特化采用 `decltype(make_layout(make_shape(Int<kTileN>{}, Int<kStage>{}), make_stride(Int<1>{}, Int<kTileN>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L255)

<a id="type-45493f20690831-7e756d"></a> 坐标到存储偏移的映射 `SLayoutKSC` 在此特化采用 `decltype(make_layout(make_shape(Int<kTileN / kTileS>{}, Int<kTileS>{}, Int<kStage>{}), make_stride(Int<kTileS>{}, Int<1>{}, Int<kTileN>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L257)

<a id="type-45493f20690831-182157"></a> 坐标到存储偏移的映射 `WarpgroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<kWarpgroupM_>{}, Int<kWarpgroupN_>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L281)

<a id="type-45493f20690831-0315ba"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(TiledMmaQKAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L283)

<a id="type-45493f20690831-3a7ce8"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(make_tiled_mma(TiledMmaPVAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L284)

<a id="type-9fcd1a1df92bfc"></a> **`AttentionKVCachePrefillQTokenKVTensorFp8Config`**。

<a id="type-9fcd1a1df92bfc-5f6e05"></a> 坐标到存储偏移的映射 `SLayoutQAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleQ, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L170)

<a id="type-9fcd1a1df92bfc-d092e7"></a> 坐标到存储偏移的映射 `SLayoutKAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleK, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L171)

<a id="type-9fcd1a1df92bfc-6cd01c"></a> 坐标到存储偏移的映射 `SLayoutVAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleV, Tin, false>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L172)

<a id="type-9fcd1a1df92bfc-686c01"></a> 坐标到存储偏移的映射 `SLayoutVTAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleV, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L173)

<a id="type-9fcd1a1df92bfc-963af2"></a> 坐标到存储偏移的映射 `SLayoutYAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleY, Tout>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L174)

<a id="type-9fcd1a1df92bfc-1699b0"></a> 坐标到存储偏移的映射 `SLayoutQ` 在此特化采用 `decltype(tile_to_shape(SLayoutQAtom{}, make_shape(Int<kTileM>{}, Int<kTileK>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L176)

<a id="type-9fcd1a1df92bfc-36dc70"></a> 坐标到存储偏移的映射 `SLayoutK` 在此特化采用 `decltype(tile_to_shape(SLayoutKAtom{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L178)

<a id="type-9fcd1a1df92bfc-9f2968"></a> 坐标到存储偏移的映射 `SLayoutV` 在此特化采用 `decltype(tile_to_shape(SLayoutVAtom{}, make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L180)

<a id="type-9fcd1a1df92bfc-78b6be"></a> 坐标到存储偏移的映射 `SLayoutVT` 在此特化采用 `decltype(tile_to_shape( SLayoutVTAtom{}, make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage * kWarpgroupM>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L182)

<a id="type-9fcd1a1df92bfc-182e74"></a> 坐标到存储偏移的映射 `SLayoutY` 在此特化采用 `decltype(tile_to_shape(SLayoutYAtom{}, make_shape(Int<kTileM>{}, Int<kTileV>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L184)

<a id="type-9fcd1a1df92bfc-69aadf"></a> 坐标到存储偏移的映射 `SLayoutQS` 在此特化采用 `decltype(make_layout(make_shape(Int<kTileM>{}), make_stride(Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L186)

<a id="type-9fcd1a1df92bfc-182157"></a> 坐标到存储偏移的映射 `WarpgroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<kWarpgroupM_>{}, Int<kWarpgroupN_>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L205)

<a id="type-9fcd1a1df92bfc-0315ba"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(TiledMmaQKAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L207)

<a id="type-9fcd1a1df92bfc-3a7ce8"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(make_tiled_mma(TiledMmaPVAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L208)

<a id="type-a9140e72e4fd57"></a> **`AttentionPrefillConfig`**。

<a id="type-a9140e72e4fd57-5f6e05"></a> 坐标到存储偏移的映射 `SLayoutQAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleQ, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L58)

<a id="type-a9140e72e4fd57-d092e7"></a> 坐标到存储偏移的映射 `SLayoutKAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleK, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L59)

<a id="type-a9140e72e4fd57-6cd01c"></a> 坐标到存储偏移的映射 `SLayoutVAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleV, Tin, false>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L60)

<a id="type-a9140e72e4fd57-963af2"></a> 坐标到存储偏移的映射 `SLayoutYAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleY, Tout>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L61)

<a id="type-a9140e72e4fd57-1699b0"></a> 坐标到存储偏移的映射 `SLayoutQ` 在此特化采用 `decltype(tile_to_shape(SLayoutQAtom{}, make_shape(Int<kTileM>{}, Int<kTileK>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L63)

<a id="type-a9140e72e4fd57-36dc70"></a> 坐标到存储偏移的映射 `SLayoutK` 在此特化采用 `decltype(tile_to_shape(SLayoutKAtom{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L65)

<a id="type-a9140e72e4fd57-9f2968"></a> 坐标到存储偏移的映射 `SLayoutV` 在此特化采用 `decltype(tile_to_shape(SLayoutVAtom{}, make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L67)

<a id="type-a9140e72e4fd57-182e74"></a> 坐标到存储偏移的映射 `SLayoutY` 在此特化采用 `decltype(tile_to_shape(SLayoutYAtom{}, make_shape(Int<kTileM>{}, Int<kTileV>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L69)

<a id="type-a9140e72e4fd57-182157"></a> 坐标到存储偏移的映射 `WarpgroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<kWarpgroupM_>{}, Int<kWarpgroupN_>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L83)

<a id="type-a9140e72e4fd57-0315ba"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(TiledMmaQKAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L85)

<a id="type-a9140e72e4fd57-3a7ce8"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(make_tiled_mma(TiledMmaPVAtom{}, WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L86)

<a id="type-50ac6efb9085e6"></a> **`DefaultFMHAGrouped`**。

<a id="type-50ac6efb9085e6-97c819"></a> 最终 kernel 类型 `FMHAKernel` 在此特化采用 `kernel::FMHAGrouped< MM0, MM1, scalar_t, accum_t, output_t, output_accum_t, kSingleValueIteration, GroupScheduleMode_ >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L281)

<a id="type-c137a3543d3bc2"></a> **`DefaultFMHAGrouped::MM0`**。

<a id="type-c137a3543d3bc2-6d60e4"></a> 矩阵乘加路径 `DefaultThreadblockMma` 随 `DefaultMma` 的关联类型 `ThreadblockMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L160)

<a id="type-c137a3543d3bc2-a0578c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename platform::conditional< kSingleValueIteration, typename MakeCustomMma<DefaultThreadblockMma, kMaxK>::Mma, DefaultThreadblockMma>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L161)

<a id="type-d770d927f90c9a"></a> **`DefaultFMHAGrouped::MM1`**。

<a id="type-d770d927f90c9a-3e7a01"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MM0::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L257)

<a id="type-d770d927f90c9a-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L269)

<a id="type-d770d927f90c9a-fbcdf2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L270)

<a id="type-d770d927f90c9a-261b7a"></a> 访问器类型与遍历方向 `OutputTileIteratorAccum` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_accum_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L274)

<a id="type-279e6a7a91f78d"></a> **`DefaultKernel`**。

<a id="type-279e6a7a91f78d-3533d4"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `AttentionBackwardKernel< Arch, Element, true, false, kPreload, kBlockSizeI, kBlockSizeJ, kMaxK, false, true >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L63)

<a id="type-273d31db925480"></a> **`DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`**。

<a id="type-273d31db925480-6dbe7a"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `RegularWarpIterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L137)

<a id="type-6c54617cad40cb"></a> **`FMHAGrouped`**。

<a id="type-6c54617cad40cb-b02129"></a> 元素或操作数表示 `ElementQ` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L116)

<a id="type-6c54617cad40cb-d77163"></a> 元素或操作数表示 `ElementK` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L117)

<a id="type-6c54617cad40cb-26e910"></a> 元素或操作数表示 `ElementP` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L118)

<a id="type-6c54617cad40cb-fa0150"></a> 元素或操作数表示 `ElementV` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L119)

<a id="type-6c54617cad40cb-b6d9fe"></a> 元素或操作数表示 `ElementO` 在此特化采用 `output_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L120)

<a id="type-6c54617cad40cb-388700"></a> 元素或操作数表示 `ElementOAccum` 在此特化采用 `output_accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L121)

<a id="type-6c54617cad40cb-adb932"></a> 坐标到存储偏移的映射 `LayoutQ` 随 `MM0` 的关联类型 `LayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L124)

<a id="type-6c54617cad40cb-e9de57"></a> 坐标到存储偏移的映射 `LayoutK` 随 `MM0` 的关联类型 `LayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L125)

<a id="type-6c54617cad40cb-7dd091"></a> 坐标到存储偏移的映射 `LayoutP` 随 `MM0` 的关联类型 `LayoutC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L126)

<a id="type-6c54617cad40cb-33f3dd"></a> 坐标到存储偏移的映射 `LayoutV` 随 `MM1` 的关联类型 `LayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L127)

<a id="type-6c54617cad40cb-6e6d6c"></a> 坐标到存储偏移的映射 `LayoutO` 随 `MM1` 的关联类型 `LayoutC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L128)

<a id="type-4c3fe7acd8f7ee"></a> **`FlashAttnConfig`**。

<a id="type-4c3fe7acd8f7ee-d84e35"></a> 矩阵原子类型 `MMA_Atom` 在此特化采用 `std::conditional_t<std::is_same_v<T, half_t>, MMA_Atom<SM80_16x8x8_F32F16F16F32_TN>, MMA_Atom<SM80_16x8x8_F32BF16BF16F32_TN>>`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L68)

<a id="type-4c3fe7acd8f7ee-f251ff"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma( MMA_Atom{}, make_layout(Shape<Int<NWarpsPerSM>, _1, _1>{}, GenRowMajor{}), Tile<Int<16 * NWarpsPerSM>, _16, _16>{} ))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L72)

<a id="type-187fe3da8708ff"></a> **`Flash_bwd_kernel_traits`**。

<a id="type-187fe3da8708ff-04aae1"></a> 共享内存映射 `SmemLayoutAtomQdO` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<_8, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L210)

<a id="type-187fe3da8708ff-d96875"></a> 共享内存映射 `SmemLayoutQdO` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomQdO{}, make_shape(Int<kBlockM>{}, Int<kHeadDim>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L214)

<a id="type-187fe3da8708ff-ff6edf"></a> 共享内存映射 `SmemLayoutAtomKV` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<Int<kBlockM / kNWarps>, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L218)

<a id="type-187fe3da8708ff-d5b6fa"></a> 共享内存映射 `SmemLayoutKV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomKV{}, make_shape(Int<kBlockN>{}, Int<kHeadDim>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L222)

<a id="type-187fe3da8708ff-de26b0"></a> 共享内存映射 `SmemLayoutKtransposed` 在此特化采用 `decltype( composition(SmemLayoutKV{}, make_layout(Shape<Int<kHeadDim>, Int<kBlockN>>{}, GenRowMajor{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L227)

<a id="type-187fe3da8708ff-0023d6"></a> 共享内存映射 `SmemLayoutKtransposedNoSwizzle` 在此特化采用 `decltype(get_nonswizzle_portion(SmemLayoutKtransposed{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L229)

<a id="type-187fe3da8708ff-b0393b"></a> 共享内存映射 `SmemLayoutAtomPdS` 在此特化采用 `decltype( composition(Swizzle<kSwizzlePdS, 3, 3>{}, Layout<Shape<Int<kBlockM>, Int<kPBlockN>>, Stride<Int<kPBlockN>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L242)

<a id="type-187fe3da8708ff-9df6db"></a> 共享内存映射 `SmemLayoutPdS` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomPdS{}, make_shape(Int<kBlockM>{}, Int<kBlockN>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L246)

<a id="type-187fe3da8708ff-08d58c"></a> 共享内存映射 `SmemLayoutPdStransposed` 在此特化采用 `decltype( composition(SmemLayoutPdS{}, make_layout(Shape<Int<kBlockN>, Int<kBlockM>>{}, GenRowMajor{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L249)

<a id="type-187fe3da8708ff-750dd9"></a> 共享内存映射 `SmemLayoutPdStransposedNoSwizzle` 在此特化采用 `decltype(get_nonswizzle_portion(SmemLayoutPdStransposed{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L251)

<a id="type-187fe3da8708ff-8c3da6"></a> 共享内存映射 `SmemLayoutQdOtransposed` 在此特化采用 `decltype( composition(SmemLayoutQdO{}, make_layout(Shape<Int<kHeadDim>, Int<kBlockM>>{}, GenRowMajor{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L255)

<a id="type-187fe3da8708ff-4abbe4"></a> 共享内存映射 `SmemLayoutQdOtransposedNoSwizzle` 在此特化采用 `decltype(get_nonswizzle_portion(SmemLayoutQdOtransposed{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L257)

<a id="type-187fe3da8708ff-657f87"></a> 共享内存映射 `SmemLayoutAtomdKV` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<_8, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L259)

<a id="type-187fe3da8708ff-96c8cf"></a> 共享内存映射 `SmemLayoutdKV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomdKV{}, make_shape(Int<kBlockN>{}, Int<kHeadDim>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L263)

<a id="type-187fe3da8708ff-3d5258"></a> 共享内存映射 `SmemLayoutAtomdQ` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<_8, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L268)

<a id="type-187fe3da8708ff-20c386"></a> 共享内存映射 `SmemLayoutdQ` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomdQ{}, make_shape(Int<kBlockM>{}, Int<kHeadDim>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L272)

<a id="type-187fe3da8708ff-594bdf"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<kNThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L298)

<a id="type-187fe3da8708ff-85d540"></a> 全局搬运的 tile 映射 `GmemTiledCopyQKV` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<Gmem_copy_struct, elem_type>{}, GmemLayoutAtom{}, Layout<Shape<_1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L308)

<a id="type-187fe3da8708ff-b7613a"></a> 全局搬运的 tile 映射 `GmemTiledCopydO` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, elem_type>{}, GmemLayoutAtom{}, Layout<Shape < _1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L312)

<a id="type-187fe3da8708ff-d8d788"></a> 全局搬运的 tile 映射 `GmemTiledCopydKV` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, elem_type>{}, GmemLayoutAtom{}, Layout<Shape < _1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L316)

<a id="type-187fe3da8708ff-041328"></a> 全局搬运的 tile 映射 `GmemTiledCopydQ` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, elem_type>{}, GmemLayoutAtom{}, Layout<Shape < _1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L320)

<a id="type-187fe3da8708ff-eb1da8"></a> 全局内存映射 `GmemLayoutAtomdQaccum` 在此特化采用 `std::conditional_t< kBlockKSmem == 32, Layout<Shape <_32, _8>, Stride< _8, _1>>, Layout<Shape <_16, _16>, Stride< _16, _1>> >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L324)

<a id="type-187fe3da8708ff-f89e41"></a> 全局搬运的 tile 映射 `GmemTiledCopydQaccum` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, GmemLayoutAtomdQaccum{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L331)

<a id="type-9f572c3b36ed59"></a> **`Flash_fwd_kernel_traits`**。

<a id="type-9f572c3b36ed59-260f24"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< typename Base::MMA_Atom_Arch, Layout<Shape<Int<kNWarps>,_1,_1>>, Tile<Int<16 * kNWarps>, _16, _16>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L74)

<a id="type-9f572c3b36ed59-126f90"></a> 共享内存映射 `SmemLayoutAtomQ` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<_8, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L79)

<a id="type-9f572c3b36ed59-c1bfec"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomQ{}, Shape<Int<kBlockM>, Int<kHeadDim>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L84)

<a id="type-9f572c3b36ed59-a8e548"></a> 共享内存映射 `SmemLayoutKV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomQ{}, Shape<Int<kBlockN>, Int<kHeadDim>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L88)

<a id="type-9f572c3b36ed59-ae87f6"></a> 共享内存映射 `SmemLayoutVtransposed` 在此特化采用 `decltype( composition(SmemLayoutKV{}, make_layout(Shape<Int<kHeadDim>, Int<kBlockN>>{}, GenRowMajor{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L93)

<a id="type-9f572c3b36ed59-b1419a"></a> 共享内存映射 `SmemLayoutVtransposedNoSwizzle` 在此特化采用 `decltype(get_nonswizzle_portion(SmemLayoutVtransposed{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L95)

<a id="type-9f572c3b36ed59-f1fc71"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<Int<8>, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L97)

<a id="type-9f572c3b36ed59-ff3424"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomO{}, Shape<Int<kBlockM>, Int<kHeadDim>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L101)

<a id="type-9f572c3b36ed59-594bdf"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<kNThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L120)

<a id="type-9f572c3b36ed59-97086f"></a> 全局搬运的 tile 映射 `GmemTiledCopyQKV` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<Gmem_copy_struct, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L130)

<a id="type-9f572c3b36ed59-906545"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L134)

<a id="type-9f572c3b36ed59-0fe7ae"></a> 全局内存映射 `GmemLayoutAtomOaccum` 在此特化采用 `std::conditional_t< kBlockKSmem == 32, Layout<Shape <_16, _8>, Stride< _8, _1>>, Layout<Shape <_8, _16>, Stride< _16, _1>> >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L139)

<a id="type-9f572c3b36ed59-bb56c0"></a> 全局搬运的 tile 映射 `GmemTiledCopyOaccum` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, GmemLayoutAtomOaccum{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L146)

<a id="type-9f572c3b36ed59-97c753"></a> 全局内存映射 `GmemLayoutAtomRotcossin` 在此特化采用 `GmemLayoutAtom`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L150)

<a id="type-9f572c3b36ed59-a44c5f"></a> 全局搬运的 tile 映射 `GmemTiledCopyRotcossin` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint64_t>, Element>{}, GmemLayoutAtomRotcossin{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L151)

<a id="type-9f572c3b36ed59-559ac2"></a> 全局搬运的 tile 映射 `GmemTiledCopyRotcossinCont` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtomRotcossin{}, Layout<Shape < _1, _8>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L155)

<a id="type-e61c70e140b3aa"></a> **`Flash_kernel_traits`**。

<a id="type-e61c70e140b3aa-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L26)

<a id="type-aab7b52b12190d"></a> **`Flash_kernel_traits`**。条件 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800`。

<a id="type-aab7b52b12190d-47874d"></a> 矩阵原子类型 `MMA_Atom_Arch` 在此特化采用 `std::conditional_t< std::is_same_v<elem_type, half_t>, MMA_Atom<SM80_16x8x16_F32F16F16F32_TN>, MMA_Atom<SM80_16x8x16_F32BF16BF16F32_TN> >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L30)

<a id="type-067c71706ee469"></a> **`Flash_kernel_traits`**。条件 `编译分支 defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 800，前项的 else 分支`。

<a id="type-067c71706ee469-309bbf"></a> 矩阵原子类型 `MMA_Atom_Arch` 在此特化采用 `MMA_Atom<SM75_16x8x8_F32F16F16F32_TN>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L36)

<a id="type-f92bdf1271e48d"></a> **`MM0`**。

<a id="type-f92bdf1271e48d-6d60e4"></a> 矩阵乘加路径 `DefaultThreadblockMma` 随 `DefaultMma` 的关联类型 `ThreadblockMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L436)

<a id="type-f92bdf1271e48d-a0578c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename platform::conditional< kSingleValueIteration, typename MakeCustomMma<DefaultThreadblockMma, kMaxK>::Mma, DefaultThreadblockMma>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L437)

<a id="type-fe87d4018b0c41"></a> **`MM1`**。

<a id="type-fe87d4018b0c41-3e7a01"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MM0::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L525)

<a id="type-fe87d4018b0c41-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L538)

<a id="type-fe87d4018b0c41-fbcdf2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L539)

<a id="type-fe87d4018b0c41-261b7a"></a> 访问器类型与遍历方向 `OutputTileIteratorAccum` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_accum_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L543)

<a id="type-e0d476e50e256b"></a> **`MatmulDOIVJ`**。

<a id="type-e0d476e50e256b-e677fd"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L464)

<a id="type-e0d476e50e256b-2224f0"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename MakeCustomMma<typename DefaultGemm::Mma, kMaxK>::Mma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L501)

<a id="type-e0d476e50e256b-6b3a71"></a> 回写路径 `BiasGradEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L509)

<a id="type-afba0d1ab77ce3"></a> **`MatmulGradK`**。

<a id="type-afba0d1ab77ce3-0af6f3"></a> 矩阵乘加路径 `DefaultMmaFromSmemN` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MatmulQK::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L608)

<a id="type-afba0d1ab77ce3-70b239"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename platform::conditional< DefaultMmaFromSmemT::kIsTransposedA, DefaultMmaFromSmemT, DefaultMmaFromSmemN>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L621)

<a id="type-afba0d1ab77ce3-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L631)

<a id="type-afba0d1ab77ce3-cfc243"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::MakePrefetchableIterator< typename DefaultEpilogue::OutputTileIterator>::Iterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L632)

<a id="type-afba0d1ab77ce3-fb93b8"></a> tile 的表示 `AccumTileGmem` 在此特化采用 `GmemTile<typename Mma::FragmentC, (int)kNumThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L635)

<a id="type-cbb73e8abecb68"></a> **`MatmulGradQ`**。

<a id="type-cbb73e8abecb68-0c5f37"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MatmulDOIVJ::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L556)

<a id="type-cbb73e8abecb68-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L568)

<a id="type-cbb73e8abecb68-cfc243"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::MakePrefetchableIterator< typename DefaultEpilogue::OutputTileIterator>::Iterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L569)

<a id="type-cbb73e8abecb68-fb93b8"></a> tile 的表示 `AccumTileGmem` 在此特化采用 `GmemTile<typename Mma::FragmentC, (int)kNumThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L572)

<a id="type-2f31e6dfc5cfea"></a> **`MatmulGradV`**。

<a id="type-2f31e6dfc5cfea-9352e5"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MatmulQK::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, kApplyDropout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L434)

<a id="type-2f31e6dfc5cfea-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L447)

<a id="type-2f31e6dfc5cfea-cfc243"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::MakePrefetchableIterator< typename DefaultEpilogue::OutputTileIterator>::Iterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L448)

<a id="type-2f31e6dfc5cfea-fb93b8"></a> tile 的表示 `AccumTileGmem` 在此特化采用 `GmemTile<typename Mma::FragmentC, (int)kNumThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L451)

<a id="type-924ea86bd89d27"></a> **`MatmulQK`**。

<a id="type-924ea86bd89d27-d90ac5"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename MakeCustomMma<typename DefaultMma::ThreadblockMma, kMaxK>::Mma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L352)

<a id="type-ada2c7f5e5b403"></a> **`MlaSm100`**。条件 `编译分支 FLASHINFER_ATTENTION_CUTLASS_MLA_CUH_`。

<a id="type-ada2c7f5e5b403-37e683"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128, _128, Shape<_512, _64>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L46)

<a id="type-ada2c7f5e5b403-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L47)

<a id="type-ada2c7f5e5b403-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L48)

<a id="type-ada2c7f5e5b403-98841c"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L53)

<a id="type-ada2c7f5e5b403-9ce1d9"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L54)

<a id="type-ada2c7f5e5b403-9ec44c"></a> 坐标步长 `StrideO` 在此特化采用 `StrideK`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L55)

<a id="type-ada2c7f5e5b403-d42170"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, int>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L56)

<a id="type-ada2c7f5e5b403-fa5fba"></a> 最终 kernel 类型 `FmhaKernel` 在此特化采用 `fmha::kernel::Sm100FmhaMlaKernelTmaWarpspecialized< TileShape, Element, ElementAcc, ElementOut, ElementAcc, TileScheduler, /*kIsCpAsync=*/true>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cutlass_mla.cuh#L62)

<a id="type-dcb9786457d3cb"></a> **`PredicatedTileAccessIteratorResidualLast`**。

<a id="type-dcb9786457d3cb-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L467)

<a id="type-dcb9786457d3cb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L475)

<a id="type-dcb9786457d3cb-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1248)

<a id="type-dcb9786457d3cb-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1467)

<a id="type-dcb9786457d3cb-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1689)

<a id="type-dcb9786457d3cb-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1916)

<a id="type-67f928a62b724e"></a> **`PredicatedTileAccessIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather>`**。

<a id="type-67f928a62b724e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L692)

<a id="type-67f928a62b724e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L700)

<a id="type-a7f5cd8de3fe49"></a> **`PredicatedTileIteratorResidualLast`**。

<a id="type-a7f5cd8de3fe49-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1232)

<a id="type-a7f5cd8de3fe49-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1239)

<a id="type-a7f5cd8de3fe49-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1459)

<a id="type-a7f5cd8de3fe49-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1689)

<a id="type-a7f5cd8de3fe49-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L1918)

<a id="type-a1408e0893fa61"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-a1408e0893fa61-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L941)

<a id="type-a1408e0893fa61-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L948)

<a id="type-a1408e0893fa61-ba52da"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L962)

<a id="type-71109569fef753"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-71109569fef753-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L480)

<a id="type-71109569fef753-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L487)

<a id="type-5a04658c844129"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-5a04658c844129-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L184)

<a id="type-5a04658c844129-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L191)

<a id="type-5a04658c844129-7e780c"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L205)

<a id="type-b82d6a73cdf4e8"></a> **`PredicatedTileIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather>`**。

<a id="type-b82d6a73cdf4e8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L712)

<a id="type-b82d6a73cdf4e8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/predicated_tile_iterator_residual_last.h#L719)

<a id="type-b3005e887752b4"></a> **`TestbedAttention`**。

<a id="type-b3005e887752b4-52a506"></a> 元素或操作数表示 `ElementQ` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L326)

<a id="type-b3005e887752b4-2b2a64"></a> 元素或操作数表示 `ElementK` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L327)

<a id="type-b3005e887752b4-0b3c8e"></a> 元素或操作数表示 `ElementP` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L328)

<a id="type-b3005e887752b4-75fe77"></a> 元素或操作数表示 `ElementV` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L330)

<a id="type-b3005e887752b4-74d9cb"></a> 元素或操作数表示 `ElementO` 随 `Attention` 的关联类型 `output_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L331)

<a id="type-b3005e887752b4-b1cbf8"></a> 元素或操作数表示 `ElementNorm` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L335)

<a id="type-b3005e887752b4-a1c299"></a> 元素或操作数表示 `ElementSum` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L336)

<a id="type-b3005e887752b4-bb605d"></a> 元素或操作数表示 `ElementSoftmaxCompute` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L337)

<a id="type-b3005e887752b4-623c67"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L339)

<a id="type-b3005e887752b4-141789"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L340)

<a id="type-b3005e887752b4-c9e0b6"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L341)

<a id="type-b3005e887752b4-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L342)

<a id="type-b3005e887752b4-809972"></a> 坐标到存储偏移的映射 `LayoutO` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L343)

<a id="type-1541982d040037"></a> **`TestbedAttention`**。

<a id="type-1541982d040037-b02129"></a> 元素或操作数表示 `ElementQ` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L386)

<a id="type-1541982d040037-d77163"></a> 元素或操作数表示 `ElementK` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L387)

<a id="type-1541982d040037-26e910"></a> 元素或操作数表示 `ElementP` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L388)

<a id="type-1541982d040037-fa0150"></a> 元素或操作数表示 `ElementV` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L390)

<a id="type-1541982d040037-b6d9fe"></a> 元素或操作数表示 `ElementO` 在此特化采用 `output_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L391)

<a id="type-1541982d040037-388700"></a> 元素或操作数表示 `ElementOAccum` 在此特化采用 `output_accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L392)

<a id="type-1541982d040037-ae183e"></a> 元素或操作数表示 `ElementNorm` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L396)

<a id="type-1541982d040037-62271d"></a> 元素或操作数表示 `ElementSum` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L397)

<a id="type-1541982d040037-ee0c44"></a> 元素或操作数表示 `ElementSoftmaxCompute` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L398)

<a id="type-1541982d040037-623c67"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L400)

<a id="type-1541982d040037-141789"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L401)

<a id="type-1541982d040037-c9e0b6"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L402)

<a id="type-1541982d040037-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L403)

<a id="type-1541982d040037-809972"></a> 坐标到存储偏移的映射 `LayoutO` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L404)

<a id="type-0ecb22b0fa58f1"></a> **`TileSmemLoader`**。

<a id="type-0ecb22b0fa58f1-6e450a"></a> tile 的表示 `SmemTile` 在此特化采用 `AlignedBuffer<scalar_t, ThreadblockTileShape::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L51)

<a id="type-0ecb22b0fa58f1-e83124"></a> 访问器类型与遍历方向 `GmemTileIterator` 在此特化采用 `transform::threadblock::PredicatedTileIterator< ThreadblockTileShape, scalar_t, layout::RowMajor, 0, ThreadMap>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L61)

<a id="type-0ecb22b0fa58f1-142152"></a> 访问器类型与遍历方向 `SmemTileIterator` 在此特化采用 `transform::threadblock::RegularTileIterator< ThreadblockTileShape, scalar_t, layout::RowMajor, 0, ThreadMap>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L69)

<a id="type-fa1da6bf8f361f"></a> **`TllmFmhaKernelFactory`**。

<a id="type-fa1da6bf8f361f-c4a2e0"></a> 最终 kernel 类型 `KernelType` 在此特化采用 `TllmGenFmhaKernel`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L1070)

<a id="type-2de5f40c7b606e"></a> **`TllmGenFmhaKernel`**。

<a id="type-2de5f40c7b606e-5ee842"></a> 最终 kernel 类型 `KernelMeta` 在此特化采用 `tensorrt_llm::kernels::TllmGenFmhaKernelMetaInfo`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L101)

<a id="type-2de5f40c7b606e-5833ef"></a> 最终 kernel 类型 `SelectKernelParams` 在此特化采用 `TllmGenSelectKernelParams`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L103)

<a id="type-4a66929fce4a3b"></a> **`WarpIteratorFromSmem`**。

<a id="type-4a66929fce4a3b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L81)

<a id="type-4a66929fce4a3b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L98)

<a id="type-12b45c5848c0fc"></a> **`array`**。

<a id="type-12b45c5848c0fc-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array.hpp#L44)

<a id="type-93b1b82e611ca1"></a> **`array<T, 0>`**。

<a id="type-93b1b82e611ca1-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array.hpp#L201)

<a id="type-73bc4a9e2cc5e9"></a> **`array_subbyte`**。

<a id="type-73bc4a9e2cc5e9-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L381)

<a id="type-1434c5d23dc203"></a> **`mx_float4_t`**。

<a id="type-1434c5d23dc203-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L499)

<a id="type-0875fa3ee90e23"></a> **`mx_float6_t`**。

<a id="type-0875fa3ee90e23-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L487)

<a id="type-bdce3090b1255c"></a> **`mx_float8_t`**。

<a id="type-bdce3090b1255c-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float8.h#L1311)

<a id="type-c479b9ae0cbd52"></a> **`nv_float4_t`**。

<a id="type-c479b9ae0cbd52-d0445b"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L511)

<a id="type-84af3bf49e0ff2"></a> **`packed_scale_t`**。

<a id="type-84af3bf49e0ff2-efe85a"></a> 流水级 `Stage` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L228)

<a id="type-71232b66064b0c"></a> **`subbyte_iterator`**。

<a id="type-71232b66064b0c-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L217)

<a id="type-636c520df86dd0"></a> **`subbyte_reference`**。

<a id="type-636c520df86dd0-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/container/array_subbyte.hpp#L67)

[返回PORTABLE attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
