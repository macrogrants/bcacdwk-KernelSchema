# SM100 primitives · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## common_subroutine · `::retrieve_mask_and_reduce_p`

<a id="gate-e527a03482c5b8a4"></a> `BARRIER_WARP13_SYNC_ID` 必须等于 `BARRIER_WARP02_SYNC_ID+1`。 [FlashMLA@9241ae3e 第 85 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/common_subroutine.h#L85)

<a id="gate-cf4eb6bb67388610"></a> `NUM_ELEMS_PER_THREAD` 必须等于 `32`。 [FlashMLA@9241ae3e 第 101 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/common_subroutine.h#L101)

## config · `KernelTemplate`

<a id="gate-c81e3c62bc96d294"></a> `(H_Q/2)*D_Q*bf16 的字节数` 最小为 `NUM_EPI_SPLITKV_BUFS*(H_Q/2)*(B_EPI_SPLITKV*2)*float 的字节数`。 [FlashMLA@9241ae3e 第 73 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L73)

<a id="gate-17c8a9286ff54abc"></a> `D_NOPE + D_ROPE` 必须等于 `D_Q`。 [FlashMLA@9241ae3e 第 42 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L42)

<a id="gate-2829910945adeab3"></a> `D_QK` 必须等于 `512`。 [FlashMLA@9241ae3e 第 47 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L47)

<a id="gate-6237ed6dd0aceb8a"></a> `D_Q_SW128 + D_Q_SW64` 必须等于 `D_Q`。 [FlashMLA@9241ae3e 第 54 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L54)

<a id="gate-24301ecfb69a9b4a"></a> `D_V` 必须等于 `512`。 [FlashMLA@9241ae3e 第 101 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L101)

<a id="gate-daf6b0c499a29a71"></a> 同时满足：（`D_sQ` 可被 `64` 整除）；（`D_tQ` 可被 `64` 整除）；（`D_sQ + D_tQ` 必须等于 `D_Q`）。 [FlashMLA@9241ae3e 第 44 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L44)

## config · `KernelTemplate::SharedMemoryPlan`

<a id="gate-a0d3fdb755c12654"></a> `cosize_v<SmemLayoutQTiles<D_Q/64>>` 最大为 `cosize_v<SmemLayoutQTiles<NUM_sQ_TILES>> + cosize_v<SmemLayoutV>`。 [FlashMLA@9241ae3e 第 100 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L100)

<a id="gate-0b9e0b1c4d1b5d47"></a> `dequant 的字节数` 最小为 `bf16 的字节数 * (B_H*D_Q)`。 [FlashMLA@9241ae3e 第 174 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L174)

## config · `KernelTemplate::tmem_cols`

<a id="gate-3db38d849ef79780"></a> `p+64` 最大为 `q`。 [FlashMLA@9241ae3e 第 54 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L54)

## helpers · `::make_umma_canonical_k_major_layout`

<a id="gate-dab4f23515dc9218"></a> `base_atom_type`、`void` 必须不满足“类型相同”。 [FlashMLA@9241ae3e 第 95 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L95)

## helpers · `::make_umma_canonical_mn_major_layout`

<a id="gate-d20231a9382c8296"></a> `base_atom_type`、`void` 必须不满足“类型相同”。 [FlashMLA@9241ae3e 第 120 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L120)

## helpers · `::utcmma_ss`

<a id="gate-1551333015fc0091"></a> `sA_frag 的 mode 1 长度` 必须等于 `tC_frag 的 mode 1 长度`。 [FlashMLA@9241ae3e 第 31 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L31)

<a id="gate-9c4fb4d56e06d9b6"></a> `sA_frag 的 mode 1 长度` 必须等于 `tC_frag 的 mode 1 长度`。 [cuLA@6cacc37f 第 69 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L69)

<a id="gate-dffc1d5687782493"></a> `sB_frag 的 mode 1 长度` 必须等于 `tC_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 32 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L32)

<a id="gate-87eacdd5eb712bf3"></a> `sB_frag 的 mode 1 长度` 必须等于 `tC_frag 的 mode 2 长度`。 [cuLA@6cacc37f 第 70 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L70)

<a id="gate-6128b25093c442e9"></a> `sA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 30 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L30)

<a id="gate-72e6d2c47eb7c119"></a> `sA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [cuLA@6cacc37f 第 68 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L68)

## helpers · `::utcmma_ts`

<a id="gate-7fec9b69ae2ac6ce"></a> `tA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [FlashMLA@9241ae3e 第 65 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L65)

<a id="gate-7c6e933ae28ae592"></a> `tA_frag 的 mode 2 长度` 必须等于 `sB_frag 的 mode 2 长度`。 [cuLA@6cacc37f 第 103 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L103)

## intrinsics · `::tmem_ld_16dp128bNx`

<a id="gate-2494d8923ea595fe"></a> 以下任选一项：（`kNumReplications` 必须等于 `1`）；（`kNumReplications` 必须等于 `2`）；（`kNumReplications` 必须等于 `4`）；（`kNumReplications` 必须等于 `8`）；（`kNumReplications` 必须等于 `16`）；（`kNumReplications` 必须等于 `32`）；（`kNumReplications` 必须等于 `64`）。 [FlashMLA@9241ae3e 第 306 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L306)

## intrinsics · `::tmem_ld_16dp256bNx`

<a id="gate-434e21f5db5a72ed"></a> 以下任选一项：（`kNumReplications` 必须等于 `1`）；（`kNumReplications` 必须等于 `2`）；（`kNumReplications` 必须等于 `4`）；（`kNumReplications` 必须等于 `8`）；（`kNumReplications` 必须等于 `16`）；（`kNumReplications` 必须等于 `32`）。 [FlashMLA@9241ae3e 第 333 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L333)

## intrinsics · `::tmem_ld_32dp32bNx`

<a id="gate-1e3a480034d28b88"></a> 以下任选一项：（`kNumElements` 必须等于 `1`）；（`kNumElements` 必须等于 `2`）；（`kNumElements` 必须等于 `4`）；（`kNumElements` 必须等于 `8`）；（`kNumElements` 必须等于 `16`）；（`kNumElements` 必须等于 `32`）；（`kNumElements` 必须等于 `64`）；（`kNumElements` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 276 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L276)

<a id="gate-ef3c4006517ac66b"></a> 以下任选一项：（`kNumElements` 必须等于 `1`）；（`kNumElements` 必须等于 `2`）；（`kNumElements` 必须等于 `4`）；（`kNumElements` 必须等于 `8`）；（`kNumElements` 必须等于 `16`）；（`kNumElements` 必须等于 `32`）；（`kNumElements` 必须等于 `64`）；（`kNumElements` 必须等于 `128`）。 [cuLA@6cacc37f 第 185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L185)

## intrinsics · `::tmem_st_32dp32bNx`

<a id="gate-f68d4075c2f7c01f"></a> 以下任选一项：（`kNumElements` 必须等于 `1`）；（`kNumElements` 必须等于 `2`）；（`kNumElements` 必须等于 `4`）；（`kNumElements` 必须等于 `8`）；（`kNumElements` 必须等于 `16`）；（`kNumElements` 必须等于 `32`）；（`kNumElements` 必须等于 `64`）；（`kNumElements` 必须等于 `128`）。 [FlashMLA@9241ae3e 第 358 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L358)

<a id="gate-31a70cd390284d1b"></a> 以下任选一项：（`kNumElements` 必须等于 `1`）；（`kNumElements` 必须等于 `2`）；（`kNumElements` 必须等于 `4`）；（`kNumElements` 必须等于 `8`）；（`kNumElements` 必须等于 `16`）；（`kNumElements` 必须等于 `32`）；（`kNumElements` 必须等于 `64`）；（`kNumElements` 必须等于 `128`）。 [cuLA@6cacc37f 第 215 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L215)

## kda_fwd_intra_mainloop_sm100 · `KdaChunkFwdIntraMainloopSm100`

<a id="gate-509772f3e03e1132"></a> `NumEpilogueThreads` 可被 `kGmemThreadsPerRow` 整除。 [cuLA@6cacc37f 第 185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L185)

<a id="gate-afbc79a1ff5d8c30"></a> `TileT` 可被 `kGmemElemsPerStore` 整除。 [cuLA@6cacc37f 第 178 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L178)

## kda_fwd_intra_mainloop_sm100 · `KdaChunkFwdIntraMainloopSm100::inverse_loop`

<a id="gate-02d23c5351e47c63"></a> 以下任选一项：（`UseTF32Inverse` 必须为真）；（`InverseType 的字节数` 必须等于 `Element 的字节数`）。 [cuLA@6cacc37f 第 780 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L780)

## kda_fwd_recomp_w_u_mainloop_sm100 · `KdaChunkFwdRecompWUMainloopSm100`

<a id="gate-7995a747437165c9"></a> `TileK` 可被 `kGmemElemsPerStore` 整除。 [cuLA@6cacc37f 第 125 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L125)

<a id="gate-d23709a56be405ae"></a> `cutlass::NumThreadsPerWarpGroup` 可被 `kGmemThreadsPerRow` 整除。 [cuLA@6cacc37f 第 133 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L133)

## kernel · `::KernelTemplate<MODEL_TYPE> ::flash_fwd_splitkv_mla_fp8_sparse_kernel_devfunc`

<a id="gate-77b2c8ae1b49a809"></a> 当 `编译分支 defined(KERUTILS_ENABLE_SM100A)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，条件分支 (warp_idx == 4 && elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 5 && elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 6 && elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 7)` 生效时，`B_TOPK` 必须等于 `64`。 [FlashMLA@9241ae3e 第 656 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L656)

<a id="gate-61405d1aec3e3dd7"></a> 当 `编译分支 defined(KERUTILS_ENABLE_SM100A)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，条件分支 (warp_idx == 4 && elect_one_sync())` 生效时，`D_Q_SW128` 可被 `128` 整除。 [FlashMLA@9241ae3e 第 475 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L475)

<a id="gate-d28d37bc5a731b10"></a> 当 `编译分支 defined(KERUTILS_ENABLE_SM100A)，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，条件分支 (warp_idx == 4 && elect_one_sync())，条件分支 (D_Q_SW64 > 0)` 生效时，`D_Q_SW64` 可被 `64` 整除。 [FlashMLA@9241ae3e 第 500 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L500)

## kernel · `::KernelTemplate<MODEL_TYPE>::run`

<a id="gate-3cdd20b0385d9f31"></a> `D_NOPE` 可被 `8` 整除。 [FlashMLA@9241ae3e 第 910 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L910)

<a id="gate-1d3e96df13721b2d"></a> `smem_size` 必须小于 `227*1024`。 [FlashMLA@9241ae3e 第 955 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L955)

## phase1 · `::KernelTemplate<D_QK>::sparse_attn_fwd_kernel_devfunc`

<a id="gate-ed4fadb582f57919"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支，条件分支 (warpgroup_idx == 2)，前项的 else 分支，条件分支 (cta_idx == 0 && warp_idx == 12 && elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 13)` 生效时，`B_TOPK` 必须等于 `128`。 [FlashMLA@9241ae3e 第 580 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L580)

## phase1 · `::KernelTemplate<FWD_MODE, D_QK>::run`

<a id="gate-718a8c40f0733e87"></a> `D_Q` 必须等于 `512`。 [FlashMLA@9241ae3e 第 956 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L956)

<a id="gate-cafd43d6df1e60b4"></a> 以下任选一项：（`D_QK` 必须等于 `576`）；（`D_QK` 必须等于 `512`）。 [FlashMLA@9241ae3e 第 949 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L949)

## phase1 · `::KernelTemplate<FWD_MODE, D_QK>::sparse_attn_fwd_kernel_devfunc`

<a id="gate-03afc06628be54cd"></a> 当 `编译分支 KERUTILS_ENABLE_SM100A，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，前项的 else 分支，条件分支 (warpgroup_idx == 2)，条件分支 (warp_idx == 8 && cta_idx == 0 && elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 8 && cta_idx == 1 && elect_one_sync())，前项的 else 分支，条件分支 (warp_idx == 9)，条件分支 (IS_PREFILL)，前项的 else 分支` 生效时，`B_TOPK` 必须等于 `64`。 [FlashMLA@9241ae3e 第 669 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L669)

<a id="gate-600ce5332c3c3aaf"></a> 当 `编译分支 KERUTILS_ENABLE_SM100A，条件分支 (warpgroup_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)，条件分支 (!IS_DECODE)，条件分支 (elect_one_sync())` 生效时，`D_K` 必须等于 `512`。 [FlashMLA@9241ae3e 第 435 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L435)

## phase1 · `::run_fwd_phase1_kernel`

<a id="gate-30f87d90cf6af5e6"></a> 以下任选一项：（`D_QK` 必须等于 `576`）；（`D_QK` 必须等于 `512`）。 [FlashMLA@9241ae3e 第 624 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L624)

<a id="gate-412df1d355e9c75b"></a> 以下任选一项：（`D_QK` 必须等于 `576`）；（`D_QK` 必须等于 `512`）。 [FlashMLA@9241ae3e 第 589 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L589)

## sm100_mixed_dtype_blockwise_layout · `Sm100MixedInputBlockwiseScaleConfig::smem_atom_layout_scale`

<a id="gate-bc03391eda89f50e"></a> `CtaShape_MN_K` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L69)

[返回SM100 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
