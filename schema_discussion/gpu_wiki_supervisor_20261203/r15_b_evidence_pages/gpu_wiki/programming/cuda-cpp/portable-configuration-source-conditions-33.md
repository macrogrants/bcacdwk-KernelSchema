# PORTABLE · 内核配置如何取值（33）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5f816ea1ab960"></a> `::main`。流水级数 `kStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L697)

<a id="rule-f2c4432599de2"></a> `::main`。线程数 `threadsPerBlock` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/vector_add.cu#L94)

<a id="rule-f4c38d159efd9"></a> `::main`。缩放项 `A_scale` 取 `16`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_input_output_iterator.cu#L79)

<a id="rule-d377cb5c1da80"></a> `::main`。缩放项 `B_scale` 取 `8`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_input_output_iterator.cu#L80)

<a id="rule-7053008b29a6c"></a> `::main`。缩放项 `C_scale` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_input_output_iterator.cu#L81)

<a id="rule-4c0364404711c"></a> `::main`。分支 `编译分支 0`。数量 `kNumGpusRequired` 取 `8`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/4_CUDA_Libraries/conjugateGradientMultiDeviceCG/conjugateGradientMultiDeviceCG_custf.cu#L394)

<a id="rule-f6242783339ca"></a> `::main`。分支 `编译分支 0，前项的 else 分支`。数量 `kNumGpusRequired` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/4_CUDA_Libraries/conjugateGradientMultiDeviceCG/conjugateGradientMultiDeviceCG_custf.cu#L396)

<a id="rule-6d04415b98be2"></a> `::make_2d_tma_scales_a_desc`。对齐要求 `kAlignment` 取 `16 / sizeof(T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L79)

<a id="rule-7f2b4e87f9e16"></a> `::make_2d_tma_scales_b_desc_swapAB`。对齐要求 `kAlignment` 取 `16 / sizeof(T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm.cuh#L134)

<a id="rule-c4902aa0c0b46"></a> `::make_aliased_swizzled_layout_rc`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `LOG_M_TILES` 取 `LOGICAL_ROWS / S::ATOM_ROWS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L275)

<a id="rule-0df59ccba1a02"></a> `::make_aliased_swizzled_layout_rc`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `N_TILES` 取 `COLS / S::ATOM_COLS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L280)

<a id="rule-015fe3380c168"></a> `::make_aliased_swizzled_layout_rc`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_`。tile 配置 `PHYS_M_TILES` 取 `PHYS_ROWS / S::ATOM_ROWS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L276)

<a id="rule-2d8dd2df16336"></a> `::make_tiled_copy_B_warpcontiguousN`。warp 数 `kNWarpsN` 取 `TileShape_N / AtomShape_N / 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L41)

<a id="rule-8e5d44b446c6c"></a> `::make_tiled_copy_B_warpcontiguousN`。几何形状 `AtomShape_N` 取 `decltype(size<1>(AtomShape_MNK{}))::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L39)

<a id="rule-a6ec2ea0f878c"></a> `::make_tiled_copy_B_warpcontiguousN`。几何形状 `TileShape_K` 取 `decltype(tiled_mma.template tile_size_mnk<2>())::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L37)

<a id="rule-7e72cd7df197b"></a> `::make_tiled_copy_B_warpcontiguousN`。几何形状 `TileShape_N` 取 `decltype(tiled_mma.template tile_size_mnk<1>())::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L36)

<a id="rule-c6f23a4ad1f1e"></a> `::make_tiled_copy_B_warpcontiguousN`。步幅 `MMAStride_N` 取 `MMA_N * AtomShape_N * 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L42)

<a id="rule-c23e9ee9eb5d1"></a> `::make_tiled_copy_C_warpcontiguousN`。warp 数 `kNWarpsN` 取 `TileShape_N / AtomShape_N / 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L69)

<a id="rule-f3edab55e4993"></a> `::make_tiled_copy_C_warpcontiguousN`。几何形状 `AtomShape_N` 取 `decltype(size<1>(AtomShape_MNK{}))::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L67)

<a id="rule-0d736a0ee804d"></a> `::make_tiled_copy_C_warpcontiguousN`。几何形状 `TileShape_M` 取 `decltype(tiled_mma.template tile_size_mnk<0>())::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L64)

<a id="rule-cb1777e884141"></a> `::make_tiled_copy_C_warpcontiguousN`。几何形状 `TileShape_N` 取 `decltype(tiled_mma.template tile_size_mnk<1>())::value`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L65)

<a id="rule-114a8466fbe28"></a> `::make_tiled_copy_C_warpcontiguousN`。步幅 `MMAStride_N` 取 `MMA_N * AtomShape_N * 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L70)

<a id="rule-f76c5fb2475f1"></a> `::mat_transpose_padded`。tile 配置 `TILE` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L780)

<a id="rule-5d54ab04efd1d"></a> `::meta_fused_layernorm`。MMA 组织 `kUseGammaBeta` 取 `LayerNormModeTrait<mode>::use_gamma_beta`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L520)

<a id="rule-362b7250fcc1d"></a> `::meta_fused_layernorm`。线程布局 `elem_per_thread` 取 `hidden_size_pack2 / block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L517)

<a id="rule-c53580c7be51c"></a> `::meta_fused_layernorm`。缩放项 `kUseScaleShift` 取 `LayerNormModeTrait<mode>::use_scale_shift`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/fused_dit_layernorm.cuh#L521)

<a id="rule-5453b91eadec7"></a> `::mha_fwd_kvcache`。块配置 `max_num_blocks_per_seq` 取 `!paged_KV ? 0 : block_table.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1261)

<a id="rule-c326149cd12ec"></a> `::mha_fwd_kvcache`。块配置 `max_num_blocks_per_seq` 取 `!paged_KV ? 0 : block_table.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1264)

<a id="rule-1a75e00aced79"></a> `::mha_fwd_kvcache`。块配置 `num_blocks` 取 `!paged_KV ? 0 : kcache.size(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1262)

<a id="rule-13891e0773e9d"></a> `::mha_fwd_kvcache`。块配置 `num_blocks` 取 `!paged_KV ? 0 : kcache.size(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1265)

<a id="rule-fe666090ca10e"></a> `::mha_fwd_kvcache`。块配置 `page_block_size` 取 `!paged_KV ? 1 : kcache.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1263)

<a id="rule-a23c9105f6935"></a> `::mha_fwd_kvcache`。块配置 `page_block_size` 取 `!paged_KV ? 1 : kcache.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1266)

<a id="rule-0dffae58f5ed1"></a> `::mha_varlen_fwd`。块配置 `max_num_blocks_per_seq` 取 `!paged_KV ? 0 : block_table.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L580)

<a id="rule-7f9048ac6ec00"></a> `::mha_varlen_fwd`。块配置 `max_num_blocks_per_seq` 取 `!paged_KV ? 0 : block_table.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L581)

<a id="rule-4c5d8289ba202"></a> `::mha_varlen_fwd`。块配置 `num_blocks` 取 `!paged_KV ? 0 : k.size(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L581)

<a id="rule-c6993079c96f4"></a> `::mha_varlen_fwd`。块配置 `num_blocks` 取 `!paged_KV ? 0 : k.size(0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L582)

<a id="rule-e75f617242257"></a> `::mha_varlen_fwd`。块配置 `page_block_size` 取 `!paged_KV ? 1 : k.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L582)

<a id="rule-7af51cc819787"></a> `::mha_varlen_fwd`。块配置 `page_block_size` 取 `!paged_KV ? 1 : k.size(1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L583)

<a id="rule-ea2e1f00bb2f9"></a> `::mhc_post_bf16_hc4_token_vec_kernel`。线程数 `threads_per_token` 取 `kThreads / TokensPerBlock`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L316)

<a id="rule-71db985050010"></a> `::mhc_pre_big_fuse_kernel`。warp 配置 `warp_id` 取 `threadIdx.x / kWarpThreads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L217)

<a id="rule-78c7859f1be89"></a> `::moeActivation`。线程数 `kThreadsPerBlock` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cuteDslKernels/moeUtils.cu#L411)

<a id="rule-6150951638859"></a> `::moeOutputMemset`。线程数 `kThreadsPerBlock` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cuteDslKernels/moeUtils.cu#L313)

<a id="rule-b7eca0252c813"></a> `::moePermute`。线程数 `kThreadsPerBlock` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cuteDslKernels/moeUtils.cu#L112)

<a id="rule-983da0df2e0a4"></a> `::moeUnpermute`。线程数 `kThreadsPerBlock` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cuteDslKernels/moeUtils.cu#L215)

<a id="rule-276a526f05025"></a> `::moe_a2a_prepare_combine_launch`。块配置 `kBlockSize` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L964)

<a id="rule-c21d544dcfc48"></a> `::moe_a2a_sanitize_expert_ids_launch`。块配置 `kBlockSize` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L1074)

<a id="rule-1256b5f65fe1e"></a> `::moe_bgmv_shrink_sliced_kernel`。tile 配置 `num_tiles` 取 `(feat_in + tile_size - 1) / tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L64)

<a id="rule-8b82587e9bbe5"></a> `::moe_bgmv_shrink_sliced_kernel`。tile 配置 `rank_tile_idx` 取 `blockIdx.y`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L58)

<a id="rule-975f84a9c0fdd"></a> `::moe_bgmv_shrink_sliced_kernel`。块配置 `pair_block_idx` 取 `blockIdx.x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L57)

<a id="rule-f6e44c88287ee"></a> `::moe_bgmv_shrink_sliced_kernel`。尺寸 `tile_size` 取 `tx * ty * vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L63)

<a id="rule-fd6f0a07d348d"></a> `::multi_stage_with_kvcache_dim128_async`。分支 `条件分支 (block_size == 32)`。块配置 `kBlockSize` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_with_kvcache_dim128.cu#L97)

<a id="rule-93a9f21cd3382"></a> `::multi_stage_with_kvcache_dim128_async`。分支 `条件分支 (block_size == 32)，前项的 else 分支，条件分支 (block_size == 64)`。块配置 `kBlockSize` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/multi_stage_with_kvcache_dim128.cu#L104)

<a id="rule-67f192095c0a5"></a> `::mxfp8_bmm_impl`。对齐要求 `alignment` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mxfp8_gemm_cutlass.cu#L245)

<a id="rule-185fdf45031d1"></a> `::namespace`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L40)

<a id="rule-7067cf4db4c80"></a> `::namespace`。warp 大小 `is_valid_logical_warp_size_v` 取 `LogicalWarpSize >= 1 && LogicalWarpSize <= detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L23)

<a id="rule-f246faecdcb08"></a> `::namespace`。warp 配置 `WARP_MASK` 取 `0xffffffff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L41)

<a id="rule-2b08331a9d294"></a> `::namespace`。warp 配置 `is_full_warp` 取 `LogicalWarpSize == detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L31)

<a id="rule-aca9d6b8e524e"></a> `::namespace`。warp 配置 `is_full_warp` 取 `LogicalWarpSize == detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L45)

<a id="rule-97bd628c14768"></a> `::namespace`。warp 配置 `is_single_logical_warp` 取 `is_full_warp &#124;&#124; !::cuda::is_power_of_two(LogicalWarpSize)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L32)

<a id="rule-8c23cbed45ffd"></a> `::namespace`。warp 配置 `is_single_logical_warp` 取 `is_full_warp &#124;&#124; !::cuda::is_power_of_two(LogicalWarpSize)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L46)

<a id="rule-4433017494719"></a> `::namespace`。参与组或分组 `MAX_GROUP_COUNT_PER_BLOCK` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L64)

<a id="rule-47641db911917"></a> `::namespace`。块配置 `BYTES_PER_128B_BLOCK` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L48)

<a id="rule-8750e349f4896"></a> `::namespace`。块配置 `BYTES_PER_16B_BLOCK` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L51)

<a id="rule-9eb68bef6d55f"></a> `::namespace`。块配置 `INTS_PER_128B_BLOCK` 取 `BYTES_PER_128B_BLOCK / sizeof(int)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L54)

<a id="rule-2ab82dca69fd0"></a> `::namespace`。块配置 `UINT64_PER_128B_BLOCK` 取 `BYTES_PER_128B_BLOCK / sizeof(uint64_t)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/moeCommKernelsCommon.h#L57)

<a id="rule-12761e75cc79f"></a> `::namespace detail::merge`。线程布局 `fallback_ITEMS_PER_THREAD` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge.cuh#L38)

<a id="rule-4154ac92bae47"></a> `::namespace detail::merge`。线程数 `fallback_BLOCK_THREADS` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge.cuh#L37)

<a id="rule-cf53d81a2bc8e"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L564)

<a id="rule-3e9f26998db02"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L591)

<a id="rule-b1a536f855f13"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L671)

<a id="rule-85318a151177a"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L680)

<a id="rule-85c09cf91658b"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L689)

<a id="rule-a32fd20389dfa"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L692)

<a id="rule-1a6c44c4fb62a"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `288`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L543)

<a id="rule-20428d1b8c714"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `320`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L534)

<a id="rule-d08923aad3d1a"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `320`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L555)

<a id="rule-2f66960f69b23"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `352`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L674)

<a id="rule-d4614cc2b1a97"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `352`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L677)

<a id="rule-dcaa4e115e8e9"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L494)

<a id="rule-36162e0e82927"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L495)

<a id="rule-513e94a87f409"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L500)

<a id="rule-1c2c3edab66f9"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L501)

<a id="rule-e1cd4a669cf90"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L502)

<a id="rule-316598826df46"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L506)

<a id="rule-df468e2336123"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L549)

<a id="rule-f2a0a3857b45b"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L588)

<a id="rule-b06d0acf97dc2"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L594)

<a id="rule-7544c6835d906"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L609)

<a id="rule-073502af9af79"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L621)

<a id="rule-0a89e8e85a0d0"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L648)

<a id="rule-6f18161362854"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L657)

<a id="rule-0d411daf244b4"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `384`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L686)

<a id="rule-a7bef66dce1fb"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `416`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L639)

<a id="rule-d6f4786a5c1c6"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `448`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L489)

<a id="rule-60f4464c2a862"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `448`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L503)

<a id="rule-b755cbc4a20a4"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `448`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L606)

<a id="rule-6913c1db7d36e"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `448`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L645)

<a id="rule-628fbb49f22ca"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `448`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L660)

<a id="rule-a50bd11e57b5d"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `448`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L663)

<a id="rule-e7f50cbd106cc"></a> `::namespace detail::radix_sort`。线程数 `threads` 取 `512`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L482)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
