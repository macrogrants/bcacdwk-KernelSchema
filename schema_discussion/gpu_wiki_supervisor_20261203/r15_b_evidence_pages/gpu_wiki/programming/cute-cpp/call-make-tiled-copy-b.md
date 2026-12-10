# make_tiled_copy_B · 调用时的参数与作用域

按 B 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f4427588a47595"></a> copy atom为 `S2RCopyAtomB{}`，目标分片/映射为 `tiled_mma`。 [hgemm_mma_stage_tn_cute.cu 第 93 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L93)

<a id="args-f7118173dd7678"></a> copy atom为 `typename Kernel_traits::SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma`。 [flash_fwd_kernel.h 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L203)

<a id="args-458ef12f0466b0"></a> copy atom为 `typename Kernel_traits::SmemCopyAtom{}`，目标分片/映射为 `tiled_mma`。 [flash_fwd_kernel.h 第 199 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L199)

<a id="args-2751e0565494c7"></a> `AdaBlockwiseGemmKernel`：copy atom为 `typename KT::SmemCopyAtomB{}`，目标分片/映射为 `mma`。 [sm89_fp8_gemm_1d1d.cuh 第 316 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L316)

<a id="args-ca06299a87a5a4"></a> `Alpha`：copy atom为 `s2r_atom_b`，目标分片/映射为 `mma`。 [sgemm_sm80.cu 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L181)

<a id="args-7130444f34db39"></a> `Arguments`：copy atom为 `S2RCopyB{}`，目标分片/映射为 `tiled_mma`。 [naive_ws_hgemm_sm8x.cu 第 240 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L240)

<a id="args-2dd07d63d75f6e"></a> `BlockCoord`：copy atom为 `SmemCopyAtomB{}`，目标分片/映射为 `tiled_mma`。 [sm120_mma_tma.hpp 第 484 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L484)

<a id="args-6168b974912812"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<LdsmB`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu.cuh 第 344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L344)

<a id="args-44eca62e4012aa"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<LdsmBOld`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_old`。 [kernel_checkpointing_ssu.cuh 第 747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L747)

<a id="args-512ae50fd1debf"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<SM75_U16x2_LDSM_T`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu.cuh 第 547 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L547)

<a id="args-0a538f09ce19f1"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu.cuh 第 544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L544)

<a id="args-1e31c40a11efdd"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<LdsmB`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_replay`。 [kernel_checkpointing_ssu_8bit.cuh 第 350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L350)

<a id="args-66843e45bb7637"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<LdsmBOld`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_old`。 [kernel_checkpointing_ssu_8bit.cuh 第 1108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1108)

<a id="args-25bcaa6f5639e2"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<SM75_U16x2_LDSM_T`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu_8bit.cuh 第 1101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1101)

<a id="args-25b1cffad3efe7"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_chain`。 [kernel_checkpointing_ssu_8bit.cuh 第 381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L381)

<a id="args-314988a4c36869"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpA_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 893 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L893)

<a id="args-dfc680fc7a6e6f"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpA_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma2`。 [collective_inverse.hpp 第 1073 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1073)

<a id="args-5d342aedd5d95d"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpC_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 892 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L892)

<a id="args-efc5f624946e73"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpC_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma1`。 [collective_inverse.hpp 第 1072 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1072)

<a id="args-dba6ff98e27735"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpA_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 380 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L380)

<a id="args-117228a9844281"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpA_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma2`。 [collective_inverse.hpp 第 636 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L636)

<a id="args-6f96e61bc0b25e"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpC_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 379 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L379)

<a id="args-097ef0e3162e04"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpC_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma1`。 [collective_inverse.hpp 第 635 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L635)

<a id="args-ef72523d4a7cde"></a> `FrgTensorC`：copy atom为 `SmemCopyAtomB{}`，目标分片/映射为 `tiled_mma`。 [sm120_mma_tma.hpp 第 482 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L482)

<a id="args-799bc9740d03bd"></a> `Fused_Moe_Kernel_routine_sm80`：copy atom为 `typename KT::SmemCopyAtomB{}`，目标分片/映射为 `tiled_mma`。 [fused_moe_kernel_routine.cuh 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L247)

<a id="args-ea47532328a224"></a> `NoOpRefill`：copy atom为 `SmemCopyAtomKV{}`，目标分片/映射为 `tiled_mma_pv`。 [mainloop.cuh 第 569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L569)

<a id="args-9781cb605eb83e"></a> `NoOpRefill`：copy atom为 `SmemCopyAtomKV{}`，目标分片/映射为 `tiled_mma_qk`。 [mainloop.cuh 第 564 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L564)

<a id="args-81a556d72d2125"></a> `Params`：copy atom为 `CopyAlphaAtom{}`，目标分片/映射为 `tiledmma_bf16_subchunk`。 [mainloop_kda_fwd.hpp 第 1482 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1482)

<a id="args-037e0f40260671"></a> `Params`：copy atom为 `CopyQKAtom_LDSM{}`，目标分片/映射为 `tiledmma_bf16_subchunk`。 [mainloop_kda_fwd.hpp 第 1485 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1485)

<a id="args-bc5e4508c98eb1"></a> `Params`：copy atom为 `SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma`。 [mainloop_fwd_sm80.hpp 第 374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L374)

<a id="args-f7cf95fd058c72"></a> `Params`：copy atom为 `SmemCopyAtom{}`，目标分片/映射为 `tiled_mma`。 [mainloop_fwd_sm80.hpp 第 372 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L372)

<a id="args-367a1b6f1a24ed"></a> `Params`：copy atom为 `cute::conditional_return<MmadQEvenN>(SmemCopyAtomTransposed{}, SmemCopyAtomTransposedHalf{})`，目标分片/映射为 `tiled_mma_dQ`。 [mainloop_bwd_sm80.hpp 第 510 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L510)

<a id="args-44c95c61e7f926"></a> `Params`：copy atom为 `cute::conditional_return<MmadQEvenN>(SmemCopyAtom{}, SmemCopyAtomHalf{})`，目标分片/映射为 `tiled_mma_dQ`。 [mainloop_bwd_sm80.hpp 第 505 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L505)

<a id="args-2361eda308f620"></a> `Params`：copy atom为 `smem_copy_atom_SdP_B`，目标分片/映射为 `tiled_mma_SdP`。 [mainloop_bwd_sm80.hpp 第 476 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L476)

<a id="args-04f29d90d0dbe2"></a> `Params`：copy atom为 `smem_copy_atom_dKV_B`，目标分片/映射为 `tiled_mma_dKV`。 [mainloop_bwd_sm80.hpp 第 493 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L493)

<a id="args-9f5973ce2c2948"></a> `ProblemShape_MNKL`：copy atom为 `SmemCopyAtomB{}`，目标分片/映射为 `tiled_mma`。 [sm120_sparse_mma_tma.hpp 第 766 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L766)

<a id="args-a3b79a765514cb"></a> `ResidueMNK`：copy atom为 `SmemCopyAtomB{}`，目标分片/映射为 `tiled_mma`。 [sm70_mma_twostage.hpp 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L223)

<a id="args-ab6e23754bec7d"></a> `SharedStorage`：copy atom为 `typename KT::ABLoadConfig::SmemCopyAtomB{}`，目标分片/映射为 `mma`。 [kernel_impl.cuh 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L246)

<a id="args-b3c0a12fa923ab"></a> `SmemCopyOpA`：copy atom为 `Copy_Atom<CopyOpBType`，目标分片/映射为 `InputTypeB>{}`，值或线程布局为 `thr_mma`。 [cooperative_gemm.hpp 第 319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L319)

<a id="args-32e40567a012b1"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma_dkv`。 [flash_bwd_kernel.h 第 273 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L273)

<a id="args-32d0a34c0309cf"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma_dq`。 [flash_bwd_kernel.h 第 282 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L282)

<a id="args-eef94e21c6a839"></a> `Tiler`：copy atom为 `Copy_Atom<CArgs...> const& copy_atom`，目标分片/映射为 `TiledMMA<MArgs...>  const& mma`。 [copy_atom.hpp 第 433 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L433)

<a id="args-7b8d88bba8ec5b"></a> `has_decay`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `MmaT>{}`，值或线程布局为 `tm`。 [kernel_checkpointing_ssu_common.cuh 第 1212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1212)

<a id="args-dac3c666d56b54"></a> `has_decay`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `input_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu_common.cuh 第 920 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L920)

<a id="args-2773ae5cec1ccd"></a> `has_decay`：copy atom为 `Copy_Atom<UniversalCopy<state_t>`，目标分片/映射为 `state_t>{}`，值或线程布局为 `tm`。 [kernel_checkpointing_ssu_common.cuh 第 1215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1215)

<a id="args-ce6ee76f3eced1"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：copy atom为 `Copy_Atom<SM75_U16x2_LDSM_T`，目标分片/映射为 `DTypeKV>{}`，值或线程布局为 `tiled_mma_output`。 [decode_mla_cute_sm80.cuh 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L303)

<a id="args-873b7b1f2c5c49"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：copy atom为 `Copy_Atom<SM75_U32x2_LDSM_N`，目标分片/映射为 `DTypeKV>{}`，值或线程布局为 `tiled_mma_att`。 [decode_mla_cute_sm80.cuh 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L257)

[返回make_tiled_copy_B 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
