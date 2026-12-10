# make_tiled_copy_A · 调用时的参数与作用域

按 A 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-084cef511fc7de"></a> copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `typename T::InputT>{}`，值或线程布局为 `(typename T::TiledMMA_PV_LocalP){}`。 [splitkv_mla.cuh 第 511 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L511)

<a id="args-b0ec42d1e9e3ca"></a> copy atom为 `S2RCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [hgemm_mma_stage_tn_cute.cu 第 88 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L88)

<a id="args-a17b4d4d43d10c"></a> copy atom为 `typename Kernel_traits::SmemCopyAtom{}`，目标分片/映射为 `tiled_mma`。 [flash_fwd_kernel.h 第 193 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L193)

<a id="args-da7fc25c782970"></a> `AdaBlockwiseGemmKernel`：copy atom为 `typename KT::SmemCopyAtomA{}`，目标分片/映射为 `mma`。 [sm89_fp8_gemm_1d1d.cuh 第 310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L310)

<a id="args-365a12d05cefd0"></a> `Alpha`：copy atom为 `s2r_atom_a`，目标分片/映射为 `mma`。 [sgemm_sm80.cu 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L176)

<a id="args-13df19885111ff"></a> `Arguments`：copy atom为 `S2RCopyA{}`，目标分片/映射为 `tiled_mma`。 [naive_ws_hgemm_sm8x.cu 第 235 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L235)

<a id="args-895b88a45736d4"></a> `BlockCoord`：copy atom为 `SmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm120_mma_tma.hpp 第 478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L478)

<a id="args-5d4a6d94fd6d57"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<LdsmA`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu.cuh 第 327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L327)

<a id="args-c681ad1dfe9f78"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<LdsmAOld`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_old`。 [kernel_checkpointing_ssu.cuh 第 744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L744)

<a id="args-6bb419158f9870"></a> `CheckpointingSsuStorage`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu.cuh 第 542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L542)

<a id="args-7e2062a9768354"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<LdsmA`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_replay`。 [kernel_checkpointing_ssu_8bit.cuh 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L333)

<a id="args-6ea5bd7ceefc94"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<LdsmAOld`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_old`。 [kernel_checkpointing_ssu_8bit.cuh 第 1105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1105)

<a id="args-80343cb86a7b02"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<SM75_U16x8_LDSM_T`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma_chain`。 [kernel_checkpointing_ssu_8bit.cuh 第 816 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L816)

<a id="args-1bcf94b05837fb"></a> `CheckpointingSsuStorage8bit`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `MMA_prop::operand_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu_8bit.cuh 第 972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L972)

<a id="args-d9c94f9417b35d"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpD_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 891 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L891)

<a id="args-90bbc3d24934a9"></a> `CollectiveInverse`：copy atom为 `Copy_Atom<CopyOpD_S2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `tiled_mma1`。 [collective_inverse.hpp 第 1071 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1071)

<a id="args-c2680451220d0e"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpD_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma`。 [collective_inverse.hpp 第 378 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L378)

<a id="args-cb2365fc35190f"></a> `CollectiveInverseTF32`：copy atom为 `Copy_Atom<CopyOpD_S2R`，目标分片/映射为 `ElementView>{}`，值或线程布局为 `tiled_mma1`。 [collective_inverse.hpp 第 634 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L634)

<a id="args-3cf68b747e904d"></a> `FrgTensorC`：copy atom为 `InternalSmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 563 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L563)

<a id="args-8652c80431944e"></a> `FrgTensorC`：copy atom为 `SmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm120_mma_tma.hpp 第 476 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L476)

<a id="args-cf0f6f15fdfec2"></a> `FrgTensorC`：copy atom为 `SmemCopyAtomScale{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1184 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1184)

<a id="args-9411ff2f0a489a"></a> `FrgTensorC`：copy atom为 `SwappedSmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 824 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L824)

<a id="args-1ad55f5ef7951a"></a> `Fused_Moe_Kernel_routine_sm80`：copy atom为 `typename KT::SmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [fused_moe_kernel_routine.cuh 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L240)

<a id="args-b7c81bb208223c"></a> `LayoutOut`：copy atom为 `SmemCopyAtomScale{}`，目标分片/映射为 `tiled_mma`。 [mixed_input_utils.hpp 第 683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L683)

<a id="args-e8122a40bf3026"></a> `NoOpRefill`：copy atom为 `SmemCopyAtomQ{}`，目标分片/映射为 `tiled_mma_qk`。 [mainloop.cuh 第 559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L559)

<a id="args-291ec47bf91668"></a> `Params`：copy atom为 `CopyAlphaAtom{}`，目标分片/映射为 `tiledmma_bf16_subchunk`。 [mainloop_kda_fwd.hpp 第 1481 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1481)

<a id="args-1ca6f83dbe52b8"></a> `Params`：copy atom为 `CopyQKAtom_LDSM{}`，目标分片/映射为 `tiledmma_bf16_subchunk`。 [mainloop_kda_fwd.hpp 第 1484 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1484)

<a id="args-857260cedff8dd"></a> `Params`：copy atom为 `Copy_Atom<CopyOpR2S`，目标分片/映射为 `Element>{}`，值或线程布局为 `qk_thr_mma_rs_quar`。 [mainloop_kda_fwd.hpp 第 809 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L809)

<a id="args-937357175b439e"></a> `Params`：copy atom为 `Copy_Atom<CopyOpS2R`，目标分片/映射为 `Element>{}`，值或线程布局为 `qk_thr_mma_rs_quar`。 [mainloop_kda_fwd.hpp 第 807 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L807)

<a id="args-30a576372938c4"></a> `Params`：copy atom为 `InternalSmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L930)

<a id="args-0b9987fc43fdfb"></a> `Params`：copy atom为 `SmemCopyAtomA_LDSM{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L973)

<a id="args-86a68741856d4f"></a> `Params`：copy atom为 `SmemCopyAtomQ{}`，目标分片/映射为 `tiled_mma_qk`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1131 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1131)

<a id="args-7d91c1b4933c96"></a> `Params`：copy atom为 `SmemCopyAtomScale{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 1275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1275)

<a id="args-f798c2c0f27205"></a> `Params`：copy atom为 `SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma_dKV`。 [mainloop_bwd_sm80.hpp 第 493 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L493)

<a id="args-c7645536ddf91f"></a> `Params`：copy atom为 `SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma_dQ`。 [mainloop_bwd_sm80.hpp 第 511 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L511)

<a id="args-c00b8ca71d7ca7"></a> `Params`：copy atom为 `SmemCopyAtomV{}`，目标分片/映射为 `tiled_mma_dP`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 827 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L827)

<a id="args-54a3487c78fef2"></a> `Params`：copy atom为 `SmemCopyAtom{}`，目标分片/映射为 `tiled_mma`。 [mainloop_fwd_sm80.hpp 第 370 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L370)

<a id="args-0b0aa8cb4e55dd"></a> `Params`：copy atom为 `SmemCopyAtom{}`，目标分片/映射为 `tiled_mma_SdP`。 [mainloop_bwd_sm80.hpp 第 476 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L476)

<a id="args-161dde83066226"></a> `Params`：copy atom为 `SmemCopyAtom{}`，目标分片/映射为 `tiled_mma_dQ`。 [mainloop_bwd_sm80.hpp 第 504 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L504)

<a id="args-a3b2cfb1ee601b"></a> `Params`：copy atom为 `SwappedSmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 950 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L950)

<a id="args-86bb79ed8ac21c"></a> `ProblemShape_MNKL`：copy atom为 `SmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm120_sparse_mma_tma.hpp 第 760 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L760)

<a id="args-c37be9c3bf601d"></a> `ResidueMNK`：copy atom为 `SmemCopyAtomA{}`，目标分片/映射为 `tiled_mma`。 [sm70_mma_twostage.hpp 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L217)

<a id="args-0c8f115c3e1e31"></a> `SharedStorage`：copy atom为 `typename KT::ABLoadConfig::SmemCopyAtomA{}`，目标分片/映射为 `mma`。 [kernel_impl.cuh 第 242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L242)

<a id="args-64b96206b673b1"></a> `SmemCopyOpA`：copy atom为 `Copy_Atom<CopyOpAType`，目标分片/映射为 `InputTypeA>{}`，值或线程布局为 `thr_mma`。 [cooperative_gemm.hpp 第 312 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L312)

<a id="args-d82fdab66baf66"></a> `TensorStorage`：copy atom为 `CopyAtom{}`，目标分片/映射为 `tiled_mma`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L829)

<a id="args-95d0a6445a5681"></a> `TensorStorage`：copy atom为 `SmemCopyAtomScale{}`，目标分片/映射为 `tiled_mma`。 [mixed_input_utils.hpp 第 1243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1243)

<a id="args-aa3eb927828b82"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtomTransposed{}`，目标分片/映射为 `tiled_mma_dkv`。 [flash_bwd_kernel.h 第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L268)

<a id="args-4a541f85141f3f"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtom{}`，目标分片/映射为 `tiled_mma_dq`。 [flash_bwd_kernel.h 第 278 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L278)

<a id="args-aaa165c69e7ab7"></a> `TiledMMA`：copy atom为 `typename Kernel_traits::SmemCopyAtom{}`，目标分片/映射为 `tiled_mma_sdp`。 [flash_bwd_kernel.h 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L242)

<a id="args-6a6a5302c4bb36"></a> `Tiler`：copy atom为 `Copy_Atom<CArgs...> const& copy_atom`，目标分片/映射为 `TiledMMA<MArgs...>  const& mma`。 [copy_atom.hpp 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L424)

<a id="args-83a26e5ac73c35"></a> `has_decay`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `MmaT>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu_common.cuh 第 1372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1372)

<a id="args-fa87bb87cede49"></a> `has_decay`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `input_t>{}`，值或线程布局为 `tiled_mma`。 [kernel_checkpointing_ssu_common.cuh 第 915 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L915)

<a id="args-e951323e80d593"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：copy atom为 `Copy_Atom<SM75_U32x4_LDSM_N`，目标分片/映射为 `DTypeKV>{}`，值或线程布局为 `tiled_mma_att`。 [decode_mla_cute_sm80.cuh 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L252)

[返回make_tiled_copy_A 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
