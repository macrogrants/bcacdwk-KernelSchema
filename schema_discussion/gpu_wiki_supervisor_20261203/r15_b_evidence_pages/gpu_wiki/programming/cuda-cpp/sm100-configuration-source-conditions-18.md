# SM100 · 内核配置如何取值（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-efb46bd8e6c8c"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L119)

<a id="rule-7ddffa1aa9f4b"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L119)

<a id="rule-723d089426347"></a> `::sm100_sparse_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L431)

<a id="rule-a1d6a93642775"></a> `::sm100_sparse_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L431)

<a id="rule-79a1947c8bc0f"></a> `::sm100_sparse_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L431)

<a id="rule-f23e885bd871e"></a> `::sm100_sparse_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L431)

<a id="rule-c53f171f41f22"></a> `::sm100_sparse_get_tma_dispatch_policy`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L431)

<a id="rule-286c23f3b9b07"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesC` 取 `cute::min(EpiTiles, ExpectedStagesC)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L570)

<a id="rule-13a7af937fb9a"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesC` 取 `cute::min(EpiTiles, ExpectedStagesC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L570)

<a id="rule-638d05282356e"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesC` 取 `cute::min(EpiTiles, ExpectedStagesC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L570)

<a id="rule-cdb075b9bec63"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesC` 取 `cute::min(EpiTiles, ExpectedStagesC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L570)

<a id="rule-cbb323cf5087b"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesC` 取 `cute::min(EpiTiles, ExpectedStagesC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L570)

<a id="rule-e27e6617a589d"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, ExpectedStagesD)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L569)

<a id="rule-c020cbb3bc6a9"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, ExpectedStagesD)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L569)

<a id="rule-0da60c5133d0b"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, ExpectedStagesD)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L569)

<a id="rule-e6d9f597e81be"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, ExpectedStagesD)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L569)

<a id="rule-f52c7f4e46c90"></a> `::sm100_sparse_get_tma_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, ExpectedStagesD)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L569)

<a id="rule-e20cfaac75f28"></a> `::sm100_store_cd_swap_ab`。warp 数 `kNumWarpsPerAtom` 取 `STORE_BLOCK_N_ATOM / 32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/epilogue/sm100_store_cd_swap_ab.cuh#L67)

<a id="rule-6d5763196d663"></a> `::sm100_store_cd_swap_ab`。块配置 `STORE_BLOCK_N_ATOM` 取 `kSwizzleCDMode / sizeof(cd_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/epilogue/sm100_store_cd_swap_ab.cuh#L35)

<a id="rule-af99ef6bb551b"></a> `::sm100_tf32_hc_prenorm_gemm`。共享内存配置 `smem_a_per_stage` 取 `block_m * block_k * static_cast<int>(sizeof(nv_bfloat16))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L106)

<a id="rule-9996b9f4441f5"></a> `::sm100_tf32_hc_prenorm_gemm`。共享内存配置 `smem_b_per_stage` 取 `block_n * block_k * static_cast<int>(sizeof(float))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L107)

<a id="rule-b7a40e6e93cfa"></a> `::sm100_tf32_hc_prenorm_gemm`。块配置 `block_k` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L73)

<a id="rule-b5b654c66582c"></a> `::sm100_tf32_hc_prenorm_gemm`。块配置 `block_m` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L72)

<a id="rule-c7a7459087cd1"></a> `::sm100_tf32_hc_prenorm_gemm`。块配置 `block_n` 取 `align(n, 16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L77)

<a id="rule-975e223584eef"></a> `::sm100_tf32_hc_prenorm_gemm`。屏障 `smem_barriers` 取 `(num_stages * 4 + 1) * 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L109)

<a id="rule-018dd08efa5d8"></a> `::sm100_tf32_hc_prenorm_gemm`。线程数 `num_cast_and_reduce_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L75)

<a id="rule-c2c29cc0a5383"></a> `::sm100_tf32_hc_prenorm_gemm`。线程数 `num_mma_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp#L74)

<a id="rule-fa53e09e773c6"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `BLOCK_M * BLOCK_K * sizeof(nv_bfloat16)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L70)

<a id="rule-b6df8e066c3ac"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `BLOCK_N * BLOCK_K * sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L71)

<a id="rule-1035f7a8ea9b9"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `kNumKBlocksPerSplit` 取 `kNumKBlocks / kNumSplits`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L127)

<a id="rule-b33bcd5445a1b"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `kNumKBlocks` 取 `math::constexpr_ceil_div(SHAPE_K, BLOCK_K)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L126)

<a id="rule-7ac955b592c51"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。块配置 `kRemainKBlocks` 取 `kNumKBlocks % kNumSplits`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L128)

<a id="rule-dcd0f3e868048"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)`。流水级数 `kNumCastStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L52)

<a id="rule-ed3bbed3fb599"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumMMAThreads / 32)，前项的 else 分支`。块配置 `BLOCK_M_PER_WARP` 取 `BLOCK_M / 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L271)

<a id="rule-8d723549f52e0"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumMMAThreads / 32)，条件分支 (warp_idx == 1)`。MMA 组织 `UMMA_K` 取 `32 / sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L167)

<a id="rule-cdadb6af0bc6e"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumMMAThreads / 32)，条件分支 (warp_idx == 1)`。MMA 组织 `UMMA_M` 取 `BLOCK_M`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L165)

<a id="rule-cdea4151fdb55"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumMMAThreads / 32)，条件分支 (warp_idx == 1)`。MMA 组织 `UMMA_N` 取 `BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L166)

<a id="rule-66849613414a3"></a> `::sm100_tf32_hc_prenorm_gemm_impl`。分支 `编译分支 defined(__CLION_IDE__)，条件分支 (warp_idx < kNumMMAThreads / 32)，条件分支 (warp_idx == 1)`。访存 swizzle `BLOCK_SWIZZLED_BK` 取 `kSwizzleBMode / sizeof(float)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L168)

<a id="rule-43dbb73ae4a17"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。warp 配置 `warp_idx` 取 `cutlass::canonical_warp_idx_sync()`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L66)

<a id="rule-4aa92ecc16d91"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `idx_in_warpgroup` 取 `threadIdx.x % 128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L69)

<a id="rule-d8d0e0180483f"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。参与组或分组 `warpgroup_idx` 取 `__shfl_sync(0xffffffff, threadIdx.x / 128, 0)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L68)

<a id="rule-1af8ffaeef097"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`。块配置 `num_k_blocks` 取 `max(cute::ceil_div(topk_length, (int)B_TOPK), 1)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L71)

<a id="rule-86466e5e6d2c5"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warp_idx == 0)，前项的 else 分支，条件分支 (warpgroup_idx == 1)`。warp 数 `NUM_WARPS` 取 `4, NUM_LOCAL_ROWS_PER_WARP = (B_TOPK/4)/NUM_WARPS`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L361)

<a id="rule-87a00f8385917"></a> `::sparse_attn_fwd_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))，条件分支 (warpgroup_idx == 0)`。线程布局 `NUM_ELEMS_PER_THREAD` 取 `B_TOPK / 2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L167)

<a id="rule-cdcaae4f31e00"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L887)

<a id="rule-57746344a1d53"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1248)

<a id="rule-a751a8f0b0aa5"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L887)

<a id="rule-60b9f1f80e2a3"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1248)

<a id="rule-aa8c324e6a36e"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L887)

<a id="rule-1e668ea28f216"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1248)

<a id="rule-e9df18a542fe7"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L865)

<a id="rule-7d82442dcab7e"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1222)

<a id="rule-10007221c7215"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L887)

<a id="rule-35d296982ad0c"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1248)

<a id="rule-a30fefbc9c0f7"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L817)

<a id="rule-0ce0957534199"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1173)

<a id="rule-c5278489c0e74"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L817)

<a id="rule-d761fc354fd0d"></a> `::store`。tile 配置 `NumEpiSubtilesM` 取 `CUTE_STATIC_V(size<2>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1173)

<a id="rule-446fbcfe20665"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L886)

<a id="rule-e9cc88a82d62d"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1247)

<a id="rule-26428ee6d0229"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L886)

<a id="rule-aabc2b033538f"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1247)

<a id="rule-6a8ebcca8b007"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L886)

<a id="rule-92cb9bdec3125"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1247)

<a id="rule-40a09ae8bfb2f"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L864)

<a id="rule-4619a1d433716"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1221)

<a id="rule-91affbbf575ed"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L886)

<a id="rule-702fad97fc740"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1247)

<a id="rule-12467fa385068"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L816)

<a id="rule-ed7fae949b799"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1172)

<a id="rule-abea43aea9cf1"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L816)

<a id="rule-8e2b24c493bc3"></a> `::store`。tile 配置 `NumEpiSubtilesN` 取 `CUTE_STATIC_V(size<3>(gD_epi))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1172)

<a id="rule-281e0db289d26"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (epilogue_op.is_source_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L961)

<a id="rule-d7ba0b397fc51"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (epilogue_op.is_source_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L963)

<a id="rule-e87ad394c389d"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (epilogue_op.is_source_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L877)

<a id="rule-990eb3a3bad40"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1358)

<a id="rule-2620cff0902d3"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1358)

<a id="rule-3c3bf3c22e9aa"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1311)

<a id="rule-2429b9b8a6264"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1358)

<a id="rule-5a660d8a34670"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1332)

<a id="rule-fdefa8ed791bc"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1358)

<a id="rule-d40d7d656dfaa"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1283)

<a id="rule-4ae8fd609211c"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1283)

<a id="rule-24b09f59e8995"></a> `::store_tail`。分支 `条件分支 (ReuseSmemC)，条件分支 (fusion_callbacks.is_producer_load_needed())`。流水级数 `release_stages` 取 `cute::min(StorePipeline::UnacquiredStages, get_load_pipe_increment(cta_tile_mnk))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1273)

<a id="rule-a4731ffd0bf40"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L235)

<a id="rule-348e4239127bc"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L345)

<a id="rule-043d27363067f"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L274)

<a id="rule-39b4376ff2f1d"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L286)

<a id="rule-c20c83681e04d"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L235)

<a id="rule-7fb574ba13792"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L257)

<a id="rule-42d5e08965e51"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L256)

<a id="rule-1003493ef9eb6"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L235)

<a id="rule-5b9854951deec"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L234)

<a id="rule-229ba1b49f1da"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L244)

<a id="rule-25e9f5b9b753c"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L234)

<a id="rule-df45f307a8602"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L235)

<a id="rule-89928f12715a9"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L274)

<a id="rule-f16405910eac2"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L345)

<a id="rule-b2462b2e124b2"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L345)

<a id="rule-b4911f9945fda"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L345)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
