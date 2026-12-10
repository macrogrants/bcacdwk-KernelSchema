# tile_to_shape · 调用时的参数与作用域（4）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-af6fc4acee8121"></a> `GroupGEMMFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileN / kWarpgroupM>{}, Int<kTileM>{})`。 [config.h 第 87 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L87)

<a id="args-1349dc67e07581"></a> `GroupGEMMFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileM>{})`。 [config.h 第 86 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L86)

<a id="args-f7ac8e0d54066c"></a> `KdaChunkFwdIntraMainloopSm100`：原布局为 `UMMA::Layout_K_INTER_Atom<ku::bf16>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileT>>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 115 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L115)

<a id="args-f64a1c343a497b"></a> `KdaChunkFwdIntraMainloopSm100`：原布局为 `UMMA::Layout_K_INTER_Atom<ku::fp16>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileT>>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 119 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L119)

<a id="args-0b19a5cb0fd9c8"></a> `KdaChunkFwdIntraMainloopSm100`：原布局为 `UMMA::Layout_K_SW128_Atom<float>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileK>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 104 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L104)

<a id="args-cf512b13c120be"></a> `KdaChunkFwdIntraMainloopSm100`：原布局为 `UMMA::Layout_K_SW128_Atom<ku::tf32>{}`，目标形状为 `Shape<Int<SubTileT * NumTiles>`，mode 顺序为 `Int<TileK>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 109 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L109)

<a id="args-d56e5d61fed84b"></a> `KdaChunkFwdIntraMainloopSm100`：原布局为 `UMMA::Layout_K_SW64_Atom<ku::bf16>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileK>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 99 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L99)

<a id="args-0b4a819d9ddbf1"></a> `KdaChunkFwdRecompWUMainloopSm100`：原布局为 `UMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileK>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 65 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L65)

<a id="args-9087373915c0ed"></a> `KdaChunkFwdRecompWUMainloopSm100`：原布局为 `UMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileT>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 70 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L70)

<a id="args-f746d0c4789202"></a> `KdaChunkFwdRecompWUMainloopSm100`：原布局为 `UMMA::Layout_K_SW128_Atom<float>{}`，目标形状为 `Shape<Int<TileT>`，mode 顺序为 `Int<TileK>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 75 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L75)

<a id="args-bf3002b4ad1ec0"></a> `KdaChunkFwdRecompWUMainloopSm100`：原布局为 `UMMA::Layout_MN_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<TileK>`，mode 顺序为 `Int<TileT>>{}`，`Step<_1`，`_2>{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 86 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L86)

<a id="args-25737c4a7246b8"></a> `KernelTemplate`：原布局为 `GMMA::Layout_INTER_Atom<bf16`，目标形状为 `GMMA::Major::K>{}`，mode 顺序为 `Shape<Int<TOPK_BLOCK_SIZE>`，`_64>{}`，`Step<_1`，`_2>{}`。 [config.h 第 50 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L50)

<a id="args-4cc870b724cc12"></a> `KernelTemplate`：原布局为 `GMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<BLOCK_M>`，mode 顺序为 `Int<TOPK_BLOCK_SIZE>>{}`。 [config.h 第 86 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L86)

<a id="args-067d7cc8a3c8e6"></a> `KernelTemplate`：原布局为 `GMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H>`，mode 顺序为 `Int<64*NUM_TILES>>{}`，`Step<_1`，`_2>{}`。 [config.h 第 32 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L32)

<a id="args-477b5d160da92d"></a> `KernelTemplate`：原布局为 `GMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H>`，mode 顺序为 `Int<B_TOPK>>{}`。 [config.h 第 64 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L64)

<a id="args-6507e6a74702c4"></a> `KernelTemplate`：原布局为 `GMMA::Layout_SW128_Atom<bf16`，目标形状为 `GMMA::Major::K>{}`，mode 顺序为 `Shape<Int<BLOCK_M>`，`Int<64>>{}`。 [config.h 第 36 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L36)

<a id="args-20039c8ae1ba59"></a> `KernelTemplate`：原布局为 `GMMA::Layout_SW128_Atom<bf16`，目标形状为 `GMMA::Major::K>{}`，mode 顺序为 `Shape<Int<B_TOPK>`，`Int<64*NUM_TILES>>{}`，`Step<_1`，`_2>{}`。 [config.h 第 46 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L46)

<a id="args-5fd9ff6dada77a"></a> `KernelTemplate`：原布局为 `SmemLayoutKTile{}`，目标形状为 `Shape<Int<TOPK_BLOCK_SIZE>`，mode 顺序为 `Int<64*NUM_TILES>>{}`，`Step<_1`，`_2>{}`。 [config.h 第 57 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L57)

<a id="args-21bea98f61bf01"></a> `KernelTemplate`：原布局为 `SmemLayoutOBufAtom{}`，目标形状为 `Shape<Int<BLOCK_M>`，mode 顺序为 `Int<HEAD_DIM_V>>{}`，`Step<_1`，`_2>{}`。 [config.h 第 71 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L71)

<a id="args-8a3001418198c6"></a> `KernelTemplate`：原布局为 `SmemLayoutQTile{}`，目标形状为 `Shape<Int<BLOCK_M>`，mode 顺序为 `Int<64*NUM_TILES>>{}`，`Step<_1`，`_2>{}`。 [config.h 第 42 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L42)

<a id="args-fc83d0d827077c"></a> `LayoutAtomQuant`：原布局为 `LayoutAtomQuant{}`，目标形状为 `shape_AB`。 [gemm_operation_3x.hpp 第 319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L319)

<a id="args-9d79a4b5f1d52b"></a> `LayoutOut`：原布局为 `layout_atom`，目标形状为 `append(tile_shape, Int<Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`Stride>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [mixed_input_utils.hpp 第 516 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L516)

<a id="args-f12952944451e1"></a> `Options`：原布局为 `LayoutAtomQuant{}`，目标形状为 `shape_B`。 [55_hopper_int4_fp8_gemm.cu 第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L399)

<a id="args-8495b4e11e7658"></a> `Params`：原布局为 `SmemLayoutAtomDS{}`，目标形状为 `make_shape(Seqlen_Q, Seqlen_K, HeadNum, Batch)`，mode 顺序为 `Step<_2`，`_1`，`_3`，`_4>{}`。 [mainloop.cuh 第 194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L194)

<a id="args-bcfa3bbe280c63"></a> `PipelineStorage`：原布局为 `SmemAtomDQ{}`，目标形状为 `SmemShapeDQ{}`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L241)

<a id="args-52dbf29308ed97"></a> `RingState`：原布局为 `UMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H*2>`，mode 顺序为 `Int<64>>{}`。 [kernel.cuh 第 469 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L469)

<a id="args-8a8bdd5dd8bb42"></a> `RingState`：原布局为 `UMMA::Layout_K_SW64_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H*2>`，mode 顺序为 `Int<32>>{}`。 [kernel.cuh 第 494 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L494)

<a id="args-f0b8b81f99ef3f"></a> `SEngine`：原布局为 `make_layout(inv_smem_layout)`，目标形状为 `size<0>(stensor)`。 [copy_traits_sm90_tma.hpp 第 1428 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1428)

<a id="args-8d21dd299c53f9"></a> `SM70_CuTe_Volta, CooperativeGemm6_Half_MAA_SwizzledSmemLayouts`：原布局为 `smem_a_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_a_layout), shape<1>(gmem_a_layout))`。 [cooperative_gemm.cu 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L253)

<a id="args-8a49a8437557be"></a> `SM70_CuTe_Volta, CooperativeGemm6_Half_MAA_SwizzledSmemLayouts`：原布局为 `smem_b_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_b_layout), shape<1>(gmem_b_layout))`。 [cooperative_gemm.cu 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L257)

<a id="args-ea37289ee8383f"></a> `SM70_CuTe_Volta, CooperativeGemm6_Half_MAA_SwizzledSmemLayouts`：原布局为 `smem_c_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_c_layout), shape<1>(gmem_c_layout))`。 [cooperative_gemm.cu 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L261)

<a id="args-fee11dabd5ba06"></a> `SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle2`：原布局为 `smem_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_layout), shape<1>(gmem_layout))`。 [cooperative_copy.cu 第 457 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L457)

<a id="args-0b8199a3699679"></a> `SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle3`：原布局为 `smem_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_layout), shape<1>(gmem_layout))`。 [cooperative_copy.cu 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L474)

<a id="args-97942325ceaed1"></a> `SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle4`：原布局为 `gmem_atom_layout`，目标形状为 `make_shape(shape<0>(smem_layout), shape<1>(smem_layout))`。 [cooperative_copy.cu 第 491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L491)

<a id="args-7c1512a23639c3"></a> `SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzle5`：原布局为 `smem_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_layout), shape<1>(gmem_layout))`。 [cooperative_copy.cu 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L531)

<a id="args-dcdda509f78c52"></a> `SM80_CuTe_Ampere, CooperativeCopyDefaultSwizzleNaiveVectorizable`：原布局为 `smem_atom_layout`，目标形状为 `shape(gmem_layout)`。 [cooperative_copy.cu 第 558 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L558)

<a id="args-b014865087a8f1"></a> `SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`：原布局为 `smem_a_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_a_layout), shape<1>(gmem_a_layout))`。 [cooperative_gemm.cu 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L128)

<a id="args-ae33633a2e42d1"></a> `SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`：原布局为 `smem_b_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_b_layout), shape<1>(gmem_b_layout))`。 [cooperative_gemm.cu 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L132)

<a id="args-d2b95e7abbccd3"></a> `SM80_CuTe_Ampere, CooperativeGemm4_Half_MMA_SwizzledSmemLayouts`：原布局为 `smem_c_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_c_layout), shape<1>(gmem_c_layout))`。 [cooperative_gemm.cu 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L136)

<a id="args-e38182264ee6e9"></a> `SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`：原布局为 `smem_a_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_a_layout), shape<1>(gmem_a_layout))`。 [cooperative_gemm.cu 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L189)

<a id="args-934c98ebf232ec"></a> `SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`：原布局为 `smem_b_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_b_layout), shape<1>(gmem_b_layout))`。 [cooperative_gemm.cu 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L192)

<a id="args-c336e1f45c093c"></a> `SM80_CuTe_Ampere, CooperativeGemm5_Double_MMA_SwizzledSmemLayouts`：原布局为 `smem_c_atom_layout`，目标形状为 `make_shape(shape<0>(gmem_c_layout), shape<1>(gmem_c_layout))`。 [cooperative_gemm.cu 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L195)

<a id="args-e49d53f3346853"></a> `SM80_CuTe_Ampere, CooperativeGemmComposedStride`：原布局为 `FP16AtomLayoutRight`，目标形状为 `global_a_layout`。 [cooperative_gemm.cu 第 381 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L381)

<a id="args-8c03d132aa439f"></a> `SM80_CuTe_Ampere, CooperativeGemmComposedStride`：原布局为 `FP16AtomLayoutRight`，目标形状为 `global_b_layout`。 [cooperative_gemm.cu 第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_gemm.cu#L382)

<a id="args-949c3ba0880ec8"></a> `SM90_CuTe_Hopper, Tma_Load_1D`：原布局为 `smem_layout`，目标形状为 `Shape<_16`，mode 顺序为 `_16>{}`。 [tma_load.cu 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L99)

<a id="args-509c3be3a106a9"></a> `SM90_CuTe_Hopper, Tma_Load_Swizzle_Atoms`：原布局为 `SWIZZLE_ATOM<T>{}`，目标形状为 `Shape<_128`，mode 顺序为 `_128>{}`。 [tma_load.cu 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L243)

<a id="args-45de6dcd60d851"></a> `SM90_CuTe_Hopper, Tma_Store_Swizzle_Atoms`：原布局为 `SWIZZLE_ATOM<T>{}`，目标形状为 `Shape<_128`，mode 顺序为 `_128>{}`。 [tma_store.cu 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store.cu#L201)

<a id="args-03f27fe49a31f6"></a> `Shape`：原布局为 `ComposedLayout<A`，目标形状为 `O`，mode 顺序为 `B> const& layout`，`Shape                 const& trg_shape`，`ModeOrder             const& ord_shape = {}`。 [layout_composed.hpp 第 548 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L548)

<a id="args-754ccc0c31ad01"></a> `Shape`：原布局为 `layout.layout_b()`，目标形状为 `trg_shape`，mode 顺序为 `ord_shape`。 [layout_composed.hpp 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L552)

<a id="args-c5a8ed29ff9f06"></a> `SharedStorage`：原布局为 `smem_atom`，目标形状为 `Shape<M`，mode 顺序为 `N>{}`。 [tiled_cp_async_testbed.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L145)

<a id="args-8b18780de35a78"></a> `Sm100BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,K,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L95)

<a id="args-6b728bde586963"></a> `Sm100BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(N,K,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 105 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L105)

<a id="args-7d41c8d61223b9"></a> `Sm100BlockScaledOutputConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,N,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L211)

<a id="args-dc7766ffe09f32"></a> `Sm100BlockScaledTensorConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,N,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 230 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L230)

<a id="args-b6e0c6e6593e87"></a> `Sm100FmhaFwdEpilogueTmaWarpspecialized`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `replace<2>(TileShape{}, _2{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp 第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L56)

<a id="args-10f55a50bfea11"></a> `Sm100SsdBuilder`：原布局为 `SmemLayoutAtomPT{}`，目标形状为 `append(make_shape(get<2>(TileShape{}), get<1>(TileShape{})), Int<1>{})`。 [sm100_ssd_kernel_builder.hpp 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L204)

<a id="args-5485bc2a672619"></a> `Sm100SsdBuilder`：原布局为 `SmemLayoutAtomP{}`，目标形状为 `append(make_shape(get<1>(TileShape{}), get<2>(TileShape{})), Int<1>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_ssd_kernel_builder.hpp 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L237)

<a id="args-9226b46ccb54a8"></a> `Sm100SsdBuilder`：原布局为 `SmemLayoutAtomXT{}`，目标形状为 `make_shape(size<0>(TileShape{}), size<1>(TileShape{}), Int<StagesInput>{})`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [sm100_ssd_kernel_builder.hpp 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L222)

<a id="args-8d75353c85dc83"></a> `Sm100SsdBuilder`：原布局为 `SmemLayoutAtomY{}`，目标形状为 `make_shape(size<0>(EpilogueTile{}), size<1>(EpilogueTile{}), Int<StagesOutput>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_ssd_kernel_builder.hpp 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L233)

<a id="args-1e1f01ed064be8"></a> `Sm103BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,K)`，mode 顺序为 `Step<_2`，`_1>{}`。 [sm103_blockscaled_layout.hpp 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L92)

<a id="args-849bdafedcbcce"></a> `Sm103BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,K,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm103_blockscaled_layout.hpp 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L96)

<a id="args-2f811c3930179f"></a> `Sm103BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(N,K)`，mode 顺序为 `Step<_2`，`_1>{}`。 [sm103_blockscaled_layout.hpp 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L107)

<a id="args-f5d48eb00cbfa7"></a> `Sm103BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(N,K,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm103_blockscaled_layout.hpp 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L111)

<a id="args-38369eed3fafe9"></a> `Sm103BlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(int(0),int(0),int(0))`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm103_blockscaled_layout.hpp 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L71)

<a id="args-53ac2bb6bec17e"></a> `Sm120BlockScaledABLoadConfig`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<kStages>{})`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [builder.cuh 第 372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L372)

[返回tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
