# make_tiled_copy_C · 调用时的参数与作用域

按 C 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3744acf3fdcc8e"></a> copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `InputT>{}`，值或线程布局为 `(typename T::TiledMMA_PV_LocalP){}`。 [splitkv_mla.cuh 第 636 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L636)

<a id="args-69c1c37033cf70"></a> copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `typename T::InputT>{}`，值或线程布局为 `(typename T::TiledMMA_QK_sQ){}`。 [splitkv_mla.cuh 第 489 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L489)

<a id="args-da8db617cb732f"></a> copy atom为 `R2SCopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [group_gemm_fp8.cu 第 208 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L208)

<a id="args-7a7da305e0c0dd"></a> copy atom为 `R2SCopyAtomY{}`，目标分片/映射为 `tiled_mma`。 [gemm_bf16xfp32.cu 第 329 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L329)

<a id="args-6cb6f3aaa71c96"></a> copy atom为 `SmemTiledCopyO{}`，目标分片/映射为 `tiled_mma`。 [flash_fwd_kernel.h 第 1007 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1007)

<a id="args-9b613ffec1e410"></a> copy atom为 `typename KT::R2GStoreConfig::SmemCopyAtomR2S{}`，目标分片/映射为 `mma`。 [utils.cuh 第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L328)

<a id="args-3c3c6afcf94f09"></a> copy atom为 `typename Kernel_traits::SmemCopyAtomO{}`，目标分片/映射为 `tiled_mma`。 [flash_fwd_kernel.h 第 439 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L439)

<a id="args-febeadfd71db3b"></a> copy atom为 `typename Kernel_traits::SmemCopyAtomdKV{}`，目标分片/映射为 `tiled_mma_dkv`。 [flash_bwd_preprocess_kernel.h 第 327 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L327)

<a id="args-2f21c2f788d8a9"></a> copy atom为 `typename Kernel_traits::SmemCopyAtomdQ{}`，目标分片/映射为 `tiled_mma_dq`。 [flash_bwd_preprocess_kernel.h 第 230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L230)

<a id="args-ad094c3e914301"></a> `AdaBlockwiseGemmKernel`：copy atom为 `typename KT::SmemCopyAtomR2S{}`，目标分片/映射为 `mma`。 [sm89_fp8_gemm_1d1d.cuh 第 134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L134)

<a id="args-74fd1ae0eb1a6c"></a> `AmpereUnpredicatedFprop`：copy atom为 `SmemCopyAtomOut{}`，目标分片/映射为 `tiled_mma`。 [ampere_conv_kernel.h 第 240 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L240)

<a id="args-20f24692a23724"></a> `Arguments`：copy atom为 `R2SCopyC{}`，目标分片/映射为 `TiledMMA{}`。 [naive_ws_hgemm_sm8x.cu 第 302 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L302)

<a id="args-52e0c9b0dbe2bf"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpO_R2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 894 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L894)

<a id="args-a26831846b6d4b"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpO_R2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma2`。 [collective_inverse.hpp 第 1075 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1075)

<a id="args-8cd8b0d927956e"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpO_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma2`。 [collective_inverse.hpp 第 1074 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1074)

<a id="args-678e29d711ddd8"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpO_R2S`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 381 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L381)

<a id="args-177e115c79f927"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpO_R2S`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma2`。 [collective_inverse.hpp 第 638 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L638)

<a id="args-0f79e11db07262"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpO_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma2`。 [collective_inverse.hpp 第 637 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L637)

<a id="args-4b7f4ca802eb67"></a> `Fused_Moe_Kernel_routine_sm80`：copy atom为 `typename KT::SmemCopyAtomO{}`，目标分片/映射为 `tiled_mma`。 [fused_moe_kernel_routine.cuh 第 413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L413)

<a id="args-6111b0c4704c27"></a> `OutputWriter`：copy atom为 `SmemCopyAtomO{}`，目标分片/映射为 `tiled_mma`。 [output_writer.cuh 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L63)

<a id="args-d851de5d8558cd"></a> `Params`：copy atom为 `Copy_Atom<AutoVectorizingCopy`，目标分片/映射为 `ElementAlpha>{}`，值或线程布局为 `kv_tiled_mma`。 [mainloop_kda_fwd.hpp 第 912 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L912)

<a id="args-6f395a0509e0f7"></a> `Params`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `InverseType>{}`，值或线程布局为 `kk_tiled_mma`。 [mainloop_kda_fwd.hpp 第 983 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L983)

<a id="args-a7e7951028f6cc"></a> `Params`：copy atom为 `Copy_Atom<CopyOpR2S_Chunk`，目标分片/映射为 `Element>{}`，值或线程布局为 `qk_tiled_mma_rs`。 [mainloop_kda_fwd.hpp 第 2000 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L2000)

<a id="args-f35ee78c9778c8"></a> `Params`：copy atom为 `Copy_Atom<CopyOpR2S_Chunk`，目标分片/映射为 `InverseType>{}`，值或线程布局为 `qk_tiled_mma_rs`。 [mainloop_kda_fwd.hpp 第 2002 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L2002)

<a id="args-931193234e9140"></a> `Params`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `InverseType>{}`，值或线程布局为 `kk_tiled_mma`。 [mainloop_kda_fwd.hpp 第 996 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L996)

<a id="args-457f6fd3cb5150"></a> `Params`：copy atom为 `Copy_Atom<CopyOpS2R_Chunk`，目标分片/映射为 `Element>{}`，值或线程布局为 `qk_tiled_mma_rs`。 [mainloop_kda_fwd.hpp 第 1972 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1972)

<a id="args-28e6c660263b31"></a> `Params`：copy atom为 `Copy_Atom<CopyOpS2R_Chunk`，目标分片/映射为 `InverseType>{}`，值或线程布局为 `qk_tiled_mma_rs`。 [mainloop_kda_fwd.hpp 第 1974 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1974)

<a id="args-88d18897f7d162"></a> `Params`：copy atom为 `Copy_Atom<CopyOp_R2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiledmma_subchunk`。 [mainloop_kda_fwd.hpp 第 1487 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1487)

<a id="args-84379c7f18eb99"></a> `Params`：copy atom为 `Copy_Atom<CopyOp_R2S`，目标分片/映射为 `InverseType>{}`，值或线程布局为 `tiledmma_subchunk`。 [mainloop_kda_fwd.hpp 第 1488 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1488)

<a id="args-cb229cd3b1b051"></a> `Params`：copy atom为 `O_R2S{}`，目标分片/映射为 `o1_tiled_mma`。 [mainloop_kda_fwd.hpp 第 882 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L882)

<a id="args-37fbd293cca9a6"></a> `Params`：copy atom为 `R2SCopyAtomPdS{}`，目标分片/映射为 `tiled_mma_SdP`。 [mainloop_bwd_sm80.hpp 第 486 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L486)

<a id="args-e899782c36ae6d"></a> `Params`：copy atom为 `SK_V_S2R{}`，目标分片/映射为 `sk_tiled_mma`。 [mainloop_kda_fwd.hpp 第 831 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L831)

<a id="args-595f6f13e9c6d5"></a> `Params`：copy atom为 `SmemCopyAtomO{}`，目标分片/映射为 `tiled_mma`。 [epilogue.cuh 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L159)

<a id="args-b9205f5ba820f8"></a> `Params`：copy atom为 `SmemCopyAtomO{}`，目标分片/映射为 `tiled_mma_pv_store`。 [epilogue.cuh 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L144)

<a id="args-eca174f04f4a43"></a> `Params`：copy atom为 `SmemCopyAtomPdS{}`，目标分片/映射为 `tiled_mma_SdP`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 755 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L755)

<a id="args-7aa64e38165189"></a> `Params`：copy atom为 `SmemCopyAtomP{}`，目标分片/映射为 `tiled_mma_qk`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1026 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1026)

<a id="args-60b521e4fd66e5"></a> `Params`：copy atom为 `SmemCopyAtomdKV{}`，目标分片/映射为 `tiled_mma`。 [epilogue_bwd.hpp 第 180 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L180)

<a id="args-936aab7281ec8c"></a> `Params`：copy atom为 `SmemCopyAtomdQ{}`，目标分片/映射为 `tiled_mma_dQ`。 [flash_bwd_postprocess_kernel.h 第 219 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L219)

<a id="args-265bc48cfa2a1b"></a> `ResidueMNK`：copy atom为 `CopyAtomR2S{}`，目标分片/映射为 `tiled_mma`。 [sm70_epilogue_vectorized.hpp 第 326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L326)

<a id="args-94c7b572138df5"></a> `SmemCopyLdOpC`：copy atom为 `Copy_Atom<SmemCopyLdOpC`，目标分片/映射为 `InputTypeC>{}`，值或线程布局为 `thr_mma`。 [cooperative_gemm.hpp 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L136)

<a id="args-20b8790e73d9dc"></a> `SmemCopyLdOpC`：copy atom为 `Copy_Atom<SmemCopyStOpC`，目标分片/映射为 `InputTypeC>{}`，值或线程布局为 `thr_mma`。 [cooperative_gemm.hpp 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L152)

<a id="args-9ee63c3653a87b"></a> `TensorStorage`：copy atom为 `CopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 967 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L967)

<a id="args-3f60932a702b18"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtomdKV{}`，目标分片/映射为 `tiled_mma_dkv`。 [flash_bwd_kernel.h 第 743 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L743)

<a id="args-37b852e77b305a"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtomdQ{}`，目标分片/映射为 `tiled_mma_dq`。 [flash_bwd_kernel.h 第 286 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L286)

<a id="args-a8773b6ba91a26"></a> `Tiler`：copy atom为 `Copy_Atom<CArgs...> const& copy_atom`，目标分片/映射为 `TiledMMA<MArgs...>  const& mma`。 [copy_atom.hpp 第 442 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L442)

<a id="args-905c9336ac1ce6"></a> `TmaParams`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `bf16>{}`，值或线程布局为 `TiledMMA_QK{}`。 [config.h 第 128 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L128)

<a id="args-9b68b7d830bd39"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：copy atom为 `R2SCopyAtomP{}`，目标分片/映射为 `tiled_mma_qk`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L248)

<a id="args-764bbeae25d1bd"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：copy atom为 `R2SCopyAtomSplitY{}`，目标分片/映射为 `tiled_mma_sv`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 257 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L257)

<a id="args-4393c180443f4d"></a> `ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATIC_SPLITK_KERNELS_CUH_`：copy atom为 `R2SCopyAtomY{}`，目标分片/映射为 `tiled_mma_sv`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 254 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L254)

<a id="args-227d54cee45a84"></a> `ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_`：copy atom为 `R2SCopyAtomC{}`，目标分片/映射为 `tiled_mma_pv`。 [kernels.cuh 第 544 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L544)

<a id="args-4e4024fb45d5e2"></a> `ifndef SRC_GROUP_GEMM_KERNELS_CUH_`：copy atom为 `R2SCopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [kernels.cuh 第 499 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L499)

<a id="args-37a20269558891"></a> `ifndef SRC_STEM_STEM_KERNELS_CUH_`：copy atom为 `R2SCopyAtomC{}`，目标分片/映射为 `tiled_mma`。 [stem_kernels.cuh 第 986 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L986)

[返回make_tiled_copy_C 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
